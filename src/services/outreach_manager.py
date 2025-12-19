"""
Outreach Manager
Central coordinator for all outreach activities
"""
import os
import logging
from datetime import datetime, timedelta
from typing import Optional, List, Dict
from sqlalchemy.orm import Session

from ..models import (
    init_db, get_session,
    Company, Contact, Campaign, Template, OutreachLog, ForumPost, LandProperty, Analytics,
    ProspectCategory, ProspectStatus, OutreachChannel, OutreachStatus
)
from .email_service import get_email_service
from .forum_service import get_reddit_service, get_forum_service, get_linkedin_service
from .scheduler import get_scheduler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OutreachManager:
    """
    Central manager for all outreach activities

    Coordinates:
    - Email campaigns
    - Forum/social posting
    - Follow-up sequences
    - Analytics tracking
    """

    def __init__(self, dry_run: bool = False):
        """
        Initialize the outreach manager

        Args:
            dry_run: If True, don't actually send emails/posts
        """
        self.dry_run = dry_run
        self.db = get_session()
        self.email_service = get_email_service(dry_run=dry_run)
        self.reddit_service = get_reddit_service(dry_run=dry_run)
        self.forum_service = get_forum_service()
        self.linkedin_service = get_linkedin_service()
        self.scheduler = get_scheduler()

    def initialize_database(self):
        """Initialize the database and create tables"""
        init_db()
        logger.info("Database initialized")

    def load_prospects_from_data(self):
        """Load prospect companies from the data file into the database"""
        from data.prospect_companies import PROSPECT_COMPANIES

        for company_data in PROSPECT_COMPANIES:
            # Check if company already exists
            existing = self.db.query(Company).filter(
                Company.name == company_data['name']
            ).first()

            if not existing:
                company = Company(
                    name=company_data['name'],
                    category=company_data['category'],
                    website=company_data.get('website'),
                    linkedin_url=company_data.get('linkedin_url'),
                    description=company_data.get('description'),
                    headquarters=company_data.get('headquarters'),
                    estimated_size=company_data.get('estimated_size'),
                    dc_footprint=company_data.get('dc_footprint'),
                    expansion_news=company_data.get('expansion_news'),
                    priority_score=company_data.get('priority_score', 50)
                )
                self.db.add(company)
                self.db.flush()

                # Add contacts if provided
                for contact_data in company_data.get('contacts', []):
                    contact = Contact(
                        company_id=company.id,
                        title=contact_data.get('title'),
                        email=contact_data.get('email_pattern'),
                        is_decision_maker=True,
                        notes=f"Department: {contact_data.get('department', 'Unknown')}"
                    )
                    self.db.add(contact)

        self.db.commit()
        logger.info("Loaded prospect companies into database")

    def setup_property(self, property_data: Dict) -> LandProperty:
        """
        Set up the land property being marketed

        Args:
            property_data: Dict with property information
        """
        # Check for existing property
        existing = self.db.query(LandProperty).filter(
            LandProperty.name == property_data.get('name')
        ).first()

        if existing:
            # Update existing
            for key, value in property_data.items():
                if hasattr(existing, key):
                    setattr(existing, key, value)
            self.db.commit()
            return existing

        # Create new property
        prop = LandProperty(**property_data)
        self.db.add(prop)
        self.db.commit()
        logger.info(f"Created property: {prop.name}")
        return prop

    def create_email_template(
        self,
        name: str,
        subject: str,
        body: str,
        is_follow_up: bool = False,
        follow_up_sequence: int = 0
    ) -> Template:
        """Create an email template"""
        template = Template(
            name=name,
            channel='email',
            subject=subject,
            body=body,
            is_follow_up=is_follow_up,
            follow_up_sequence=follow_up_sequence,
            variables=['contact_name', 'contact_first_name', 'company_name',
                       'property_name', 'acreage', 'power_description', 'location']
        )
        self.db.add(template)
        self.db.commit()
        return template

    def create_campaign(
        self,
        name: str,
        channel: str,
        template_id: int,
        target_categories: List[str] = None,
        daily_limit: int = 50,
        follow_up_days: int = 7,
        max_follow_ups: int = 3
    ) -> Campaign:
        """Create an outreach campaign"""
        campaign = Campaign(
            name=name,
            channel=channel,
            template_id=template_id,
            target_categories=target_categories or ['hyperscaler', 'colocation', 'dc_developer'],
            is_active=True,
            daily_limit=daily_limit,
            follow_up_days=follow_up_days,
            max_follow_ups=max_follow_ups,
            start_date=datetime.utcnow()
        )
        self.db.add(campaign)
        self.db.commit()
        logger.info(f"Created campaign: {name}")
        return campaign

    def get_contacts_for_outreach(
        self,
        campaign: Campaign,
        limit: int = 50
    ) -> List[Contact]:
        """
        Get contacts eligible for outreach in a campaign

        Returns contacts that:
        - Belong to target categories
        - Haven't been contacted yet OR are due for follow-up
        - Haven't exceeded max follow-ups
        """
        # Get companies in target categories
        companies = self.db.query(Company).filter(
            Company.category.in_(campaign.target_categories)
        ).all()
        company_ids = [c.id for c in companies]

        # Get contacts that haven't been contacted
        contacts = self.db.query(Contact).filter(
            Contact.company_id.in_(company_ids),
            Contact.status == ProspectStatus.NEW.value,
            Contact.email.isnot(None)
        ).order_by(
            Company.priority_score.desc()
        ).limit(limit).all()

        return contacts

    def send_campaign_emails(
        self,
        campaign_id: int,
        max_emails: int = 50,
        property_id: int = None
    ) -> Dict:
        """
        Send emails for a campaign

        Args:
            campaign_id: Campaign to execute
            max_emails: Maximum emails to send
            property_id: Property to include in templates
        """
        campaign = self.db.query(Campaign).get(campaign_id)
        if not campaign or not campaign.is_active:
            return {'success': False, 'message': 'Campaign not found or inactive'}

        template = campaign.template
        if not template:
            return {'success': False, 'message': 'Campaign has no template'}

        # Get property data
        property_data = {}
        if property_id:
            prop = self.db.query(LandProperty).get(property_id)
            if prop:
                property_data = {
                    'property_name': prop.name,
                    'acreage': prop.acreage,
                    'location': f"{prop.city}, {prop.state}" if prop.city else prop.address,
                    'power_description': prop.power_available,
                    'contact_emails': [prop.contact_email] if prop.contact_email else ['mpalmisano1991@gmail.com', 'sp@funolio.com']
                }

        # Get contacts for outreach
        contacts = self.get_contacts_for_outreach(campaign, limit=max_emails)

        results = {
            'campaign_id': campaign_id,
            'total_contacts': len(contacts),
            'sent': 0,
            'failed': 0,
            'errors': []
        }

        for contact in contacts:
            # Prepare email
            variables = {
                'contact_name': contact.full_name,
                'contact_first_name': contact.first_name or 'there',
                'company_name': contact.company.name if contact.company else '',
                **property_data
            }

            # Render template
            subject = self.email_service.render_template(template.subject, variables)
            body = self.email_service.render_template(template.body, variables)

            # Send email
            result = self.email_service.send_email(
                to_email=contact.email,
                subject=subject,
                body=body
            )

            # Log the outreach
            log = OutreachLog(
                contact_id=contact.id,
                campaign_id=campaign.id,
                channel='email',
                subject=subject,
                message_body=body,
                status=OutreachStatus.SENT.value if result['success'] else OutreachStatus.FAILED.value,
                sent_at=datetime.utcnow() if result['success'] else None,
                error_message=result.get('error')
            )
            self.db.add(log)

            # Update contact status
            if result['success']:
                contact.status = ProspectStatus.CONTACTED.value
                results['sent'] += 1
            else:
                results['failed'] += 1
                results['errors'].append({
                    'contact': contact.email,
                    'error': result.get('error')
                })

        self.db.commit()
        logger.info(f"Campaign {campaign_id}: Sent {results['sent']}, Failed {results['failed']}")
        return results

    def post_to_reddit(
        self,
        subreddit: str,
        title: str,
        body: str
    ) -> Dict:
        """Post to a subreddit"""
        result = self.reddit_service.post_to_subreddit(subreddit, title, body)

        if result['success'] and not result.get('dry_run'):
            # Log the post
            post = ForumPost(
                platform='reddit',
                subreddit_or_forum=subreddit,
                title=title,
                body=body,
                url=result.get('url'),
                post_id=result.get('post_id'),
                status='posted',
                posted_at=datetime.utcnow()
            )
            self.db.add(post)
            self.db.commit()

        return result

    def get_stats(self) -> Dict:
        """Get current outreach statistics"""
        total_companies = self.db.query(Company).count()
        total_contacts = self.db.query(Contact).count()
        contacted = self.db.query(Contact).filter(
            Contact.status != ProspectStatus.NEW.value
        ).count()
        responded = self.db.query(Contact).filter(
            Contact.status == ProspectStatus.RESPONDED.value
        ).count()
        interested = self.db.query(Contact).filter(
            Contact.status == ProspectStatus.INTERESTED.value
        ).count()

        emails_sent = self.db.query(OutreachLog).filter(
            OutreachLog.channel == 'email',
            OutreachLog.status == OutreachStatus.SENT.value
        ).count()

        forum_posts = self.db.query(ForumPost).filter(
            ForumPost.status == 'posted'
        ).count()

        return {
            'companies': total_companies,
            'contacts': total_contacts,
            'contacted': contacted,
            'responded': responded,
            'interested': interested,
            'emails_sent': emails_sent,
            'forum_posts': forum_posts,
            'response_rate': f"{(responded/contacted*100):.1f}%" if contacted > 0 else "N/A",
            'last_updated': datetime.utcnow().isoformat()
        }

    def get_companies_by_category(self, category: str = None) -> List[Dict]:
        """Get companies, optionally filtered by category"""
        query = self.db.query(Company)
        if category:
            query = query.filter(Company.category == category)

        companies = query.order_by(Company.priority_score.desc()).all()

        return [{
            'id': c.id,
            'name': c.name,
            'category': c.category,
            'website': c.website,
            'priority_score': c.priority_score,
            'headquarters': c.headquarters,
            'expansion_news': c.expansion_news,
            'contacts_count': len(c.contacts)
        } for c in companies]

    def record_response(
        self,
        contact_email: str,
        response_type: str,
        notes: str = None
    ):
        """
        Record a response from a prospect

        Args:
            contact_email: Email of the contact who responded
            response_type: 'interested', 'not_interested', 'more_info', etc.
            notes: Additional notes about the response
        """
        contact = self.db.query(Contact).filter(
            Contact.email == contact_email
        ).first()

        if contact:
            if response_type == 'interested':
                contact.status = ProspectStatus.INTERESTED.value
            elif response_type == 'not_interested':
                contact.status = ProspectStatus.NOT_INTERESTED.value
            else:
                contact.status = ProspectStatus.RESPONDED.value

            if notes:
                contact.notes = f"{contact.notes or ''}\n{datetime.utcnow().date()}: {notes}".strip()

            # Update the latest outreach log
            latest_log = self.db.query(OutreachLog).filter(
                OutreachLog.contact_id == contact.id
            ).order_by(OutreachLog.created_at.desc()).first()

            if latest_log:
                latest_log.status = OutreachStatus.REPLIED.value
                latest_log.replied_at = datetime.utcnow()
                latest_log.reply_content = notes

            self.db.commit()
            logger.info(f"Recorded {response_type} response from {contact_email}")

    def snapshot_analytics(self):
        """Create a daily analytics snapshot"""
        today = datetime.utcnow().date()

        # Check if we already have today's snapshot
        existing = self.db.query(Analytics).filter(
            Analytics.date == today
        ).first()

        stats = self.get_stats()

        if existing:
            existing.emails_sent = stats['emails_sent']
            existing.forum_posts = stats['forum_posts']
            existing.prospects_responded = stats['responded']
            existing.prospects_interested = stats['interested']
        else:
            snapshot = Analytics(
                date=today,
                emails_sent=stats['emails_sent'],
                forum_posts=stats['forum_posts'],
                prospects_responded=stats['responded'],
                prospects_interested=stats['interested'],
                new_prospects=stats['contacts']
            )
            self.db.add(snapshot)

        self.db.commit()
        logger.info(f"Analytics snapshot created for {today}")


def get_outreach_manager(dry_run: bool = False) -> OutreachManager:
    """Get an outreach manager instance"""
    return OutreachManager(dry_run=dry_run)
