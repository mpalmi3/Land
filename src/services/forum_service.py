"""
Forum and Social Media Posting Service
Handles posting to Reddit, forums, and other platforms
"""
import os
import logging
from datetime import datetime
from typing import Optional, Dict, List
from jinja2 import Template

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RedditService:
    """Service for posting to Reddit"""

    def __init__(self, client_id: str = None, client_secret: str = None,
                 username: str = None, password: str = None, user_agent: str = None):
        """
        Initialize Reddit service

        Requires Reddit API credentials from https://www.reddit.com/prefs/apps
        """
        self.client_id = client_id or os.getenv('REDDIT_CLIENT_ID')
        self.client_secret = client_secret or os.getenv('REDDIT_CLIENT_SECRET')
        self.username = username or os.getenv('REDDIT_USERNAME')
        self.password = password or os.getenv('REDDIT_PASSWORD')
        self.user_agent = user_agent or os.getenv('REDDIT_USER_AGENT', 'DatacenterLandBot/1.0')
        self.reddit = None
        self.dry_run = False

    def connect(self):
        """Connect to Reddit API"""
        if not all([self.client_id, self.client_secret, self.username, self.password]):
            logger.warning("Reddit credentials not configured")
            return False

        try:
            import praw
            self.reddit = praw.Reddit(
                client_id=self.client_id,
                client_secret=self.client_secret,
                username=self.username,
                password=self.password,
                user_agent=self.user_agent
            )
            # Verify connection
            self.reddit.user.me()
            logger.info(f"Connected to Reddit as {self.username}")
            return True
        except Exception as e:
            logger.error(f"Failed to connect to Reddit: {e}")
            return False

    def post_to_subreddit(
        self,
        subreddit: str,
        title: str,
        body: str,
        flair: str = None
    ) -> Dict:
        """
        Post to a subreddit

        Args:
            subreddit: Subreddit name (without r/)
            title: Post title
            body: Post body (markdown)
            flair: Optional flair text
        """
        if self.dry_run:
            logger.info(f"[DRY RUN] Would post to r/{subreddit}")
            logger.info(f"[DRY RUN] Title: {title}")
            logger.info(f"[DRY RUN] Body: {body[:200]}...")
            return {
                'success': True,
                'message': 'Dry run - post not created',
                'dry_run': True
            }

        if not self.reddit:
            if not self.connect():
                return {
                    'success': False,
                    'message': 'Not connected to Reddit',
                    'error': 'Failed to connect'
                }

        try:
            sub = self.reddit.subreddit(subreddit)

            # Check if subreddit allows self posts
            if not sub.allow_self_posts:
                return {
                    'success': False,
                    'message': f'r/{subreddit} does not allow text posts'
                }

            # Submit post
            submission = sub.submit(title=title, selftext=body)

            # Add flair if provided and available
            if flair:
                try:
                    submission.flair.select(flair)
                except:
                    logger.warning(f"Could not set flair: {flair}")

            logger.info(f"Posted to r/{subreddit}: {submission.url}")
            return {
                'success': True,
                'message': f'Posted to r/{subreddit}',
                'url': submission.url,
                'post_id': submission.id,
                'posted_at': datetime.utcnow().isoformat()
            }

        except Exception as e:
            logger.error(f"Error posting to r/{subreddit}: {e}")
            return {
                'success': False,
                'message': 'Failed to post',
                'error': str(e)
            }

    def get_relevant_subreddits(self) -> List[Dict]:
        """Get list of relevant subreddits for datacenter land marketing"""
        return [
            {
                'name': 'datacenter',
                'subscribers': '~15k',
                'description': 'Datacenter industry discussion',
                'post_type': 'Industry news, land availability',
                'rules_note': 'Check for self-promotion rules'
            },
            {
                'name': 'CommercialRealEstate',
                'subscribers': '~50k',
                'description': 'Commercial real estate discussion',
                'post_type': 'Land listings, investment opportunities',
                'rules_note': 'Listings often allowed'
            },
            {
                'name': 'realestateinvesting',
                'subscribers': '~500k',
                'description': 'Real estate investment discussion',
                'post_type': 'Investment opportunity, land development',
                'rules_note': 'Educational posts preferred'
            },
            {
                'name': 'InfrastructureInvesting',
                'subscribers': '~5k',
                'description': 'Infrastructure investment discussion',
                'post_type': 'Infrastructure opportunities',
                'rules_note': 'Niche but relevant audience'
            },
            {
                'name': 'solar',
                'subscribers': '~100k',
                'description': 'Solar energy discussion',
                'post_type': 'Solar + datacenter hybrid potential',
                'rules_note': 'Relevant due to 350MW solar project'
            },
            {
                'name': 'energy',
                'subscribers': '~50k',
                'description': 'Energy industry discussion',
                'post_type': 'High-voltage transmission, power availability',
                'rules_note': 'Technical/industry focus'
            },
            {
                'name': 'Louisiana',
                'subscribers': '~50k',
                'description': 'Louisiana state subreddit',
                'post_type': 'Local economic development',
                'rules_note': 'Check self-promotion rules'
            },
        ]


class ForumPoster:
    """Generic forum posting service for various platforms"""

    def __init__(self):
        self.dry_run = False
        self.forums = self._get_relevant_forums()

    def _get_relevant_forums(self) -> List[Dict]:
        """Get list of relevant forums and platforms for datacenter marketing"""
        return [
            {
                'name': 'Data Center Frontier',
                'url': 'https://www.datacenterfrontier.com',
                'type': 'industry_publication',
                'posting_method': 'Press release / news submission',
                'contact': 'editorial@datacenterfrontier.com',
                'notes': 'Major industry publication. Submit as news/press release.'
            },
            {
                'name': 'Data Center Dynamics',
                'url': 'https://www.datacenterdynamics.com',
                'type': 'industry_publication',
                'posting_method': 'Press release / news submission',
                'contact': 'editorial@datacenterdynamics.com',
                'notes': 'Global datacenter news. Submit noteworthy developments.'
            },
            {
                'name': 'Data Center Knowledge',
                'url': 'https://www.datacenterknowledge.com',
                'type': 'industry_publication',
                'posting_method': 'Press release / tips',
                'contact': 'editors@datacenterknowledge.com',
                'notes': 'Industry news and analysis.'
            },
            {
                'name': 'BizJournals (New Orleans)',
                'url': 'https://www.bizjournals.com/neworleans',
                'type': 'business_news',
                'posting_method': 'Press release / news tip',
                'contact': 'neworleans@bizjournals.com',
                'notes': 'Local business news. Great for regional exposure.'
            },
            {
                'name': 'The Advocate (Louisiana)',
                'url': 'https://www.theadvocate.com',
                'type': 'regional_news',
                'posting_method': 'Press release / news tip',
                'contact': 'business@theadvocate.com',
                'notes': 'Major Louisiana newspaper.'
            },
            {
                'name': 'LoopNet',
                'url': 'https://www.loopnet.com',
                'type': 'listing_platform',
                'posting_method': 'Create listing',
                'notes': 'Commercial real estate listings. Create detailed land listing.'
            },
            {
                'name': 'Crexi',
                'url': 'https://www.crexi.com',
                'type': 'listing_platform',
                'posting_method': 'Create listing',
                'notes': 'Commercial real estate marketplace.'
            },
            {
                'name': 'CoStar',
                'url': 'https://www.costar.com',
                'type': 'listing_platform',
                'posting_method': 'Through broker or direct',
                'notes': 'Premier CRE database. May need broker relationship.'
            },
            {
                'name': 'LinkedIn',
                'url': 'https://www.linkedin.com',
                'type': 'social_professional',
                'posting_method': 'Posts, articles, InMail',
                'notes': 'Professional network. Post updates, target DC executives.'
            },
            {
                'name': 'NAIOP Louisiana',
                'url': 'https://www.naioplouisiana.org',
                'type': 'industry_association',
                'posting_method': 'Member communications',
                'notes': 'Commercial real estate development association.'
            },
            {
                'name': 'Site Selection Magazine',
                'url': 'https://siteselection.com',
                'type': 'industry_publication',
                'posting_method': 'Press release / advertising',
                'contact': 'editor@siteselection.com',
                'notes': 'Corporate site selection publication.'
            },
            {
                'name': 'Area Development',
                'url': 'https://www.areadevelopment.com',
                'type': 'industry_publication',
                'posting_method': 'Press release / site listing',
                'notes': 'Site selection and facility planning.'
            },
            {
                'name': 'Louisiana Economic Development',
                'url': 'https://www.opportunitylouisiana.gov',
                'type': 'government',
                'posting_method': 'Site listing / partnership',
                'notes': 'State economic development agency. Can list available sites.'
            },
            {
                'name': 'St. Tammany Corporation',
                'url': 'https://www.sttammanycorp.org',
                'type': 'economic_development',
                'posting_method': 'Direct contact / partnership',
                'notes': 'Local economic development. Can help promote to prospects.'
            },
        ]

    def get_posting_guide(self) -> str:
        """Get a guide for manual posting to various platforms"""
        guide = """
# Forum and Platform Posting Guide

This guide covers how to post your datacenter land opportunity to various platforms.

## Industry Publications (Submit Press Release)

### Data Center Frontier / Data Center Dynamics / Data Center Knowledge
- **Method**: Email press release to editorial team
- **Content**: Announce the land availability as news
- **Angle**: Focus on the unique aspects (500kV on-site, 350MW solar queue position)
- **Template**: Use the press release template

### Business/Regional News
- **Method**: Submit news tip or press release
- **Angle**: Economic development opportunity for Louisiana
- **Contact local reporters covering real estate/business

## Commercial Real Estate Platforms

### LoopNet / Crexi
1. Create an account
2. List as "Land for Sale"
3. Category: Industrial/Data Center
4. Include all specs: acreage, power, location, price
5. Upload property documents and images

### CoStar
- Usually requires broker relationship
- Consider partnering with a commercial broker for listing

## Social Media

### LinkedIn
1. Create posts about the opportunity
2. Use hashtags: #datacenter #infrastructure #realestate #Louisiana
3. Target: Follow and engage with DC executives
4. Consider LinkedIn articles for detailed pitch
5. Use Sales Navigator for targeted outreach

### Reddit
- Post to relevant subreddits (see list)
- Follow each subreddit's rules
- Be transparent about being the seller
- Provide value/information, not just promotion

## Economic Development Agencies

### Louisiana Economic Development
- Register the site in their available properties database
- May get included in responses to corporate site searches

### St. Tammany Corporation
- Partner with local EDC
- They may have existing relationships with site selectors

## Key Tips

1. **Be Professional**: All posts should be professional and informative
2. **Highlight Unique Value**: 500kV on-site, 350MW solar, 1,503 acres
3. **Include Contact Info**: Always include contact emails
4. **Follow Up**: Track where you've posted and monitor for responses
5. **Comply with Rules**: Each platform has posting guidelines - follow them
"""
        return guide

    def generate_press_release(self, property_data: Dict) -> str:
        """Generate a press release for the property"""
        template = """
FOR IMMEDIATE RELEASE

{{ headline }}

{{ city }}, {{ state }} – {{ date }} – {{ intro }}

{{ property_name }}, a {{ acreage }}-acre site in {{ parish }}, {{ state }}, is now available for data center or AI-compute development. The property features:

• **On-Site High-Voltage Power**: {{ power_description }}
• **Significant Acreage**: {{ acreage }} contiguous acres suitable for large-scale development
• **Renewable Energy Potential**: {{ solar_description }}
• **Strategic Location**: {{ location_description }}

{{ additional_details }}

"{{ quote }}" said {{ quote_attribution }}.

{{ louisiana_benefits }}

For more information about this opportunity, contact:
{{ contact_name }}
Email: {{ contact_email }}
{% if contact_phone %}Phone: {{ contact_phone }}{% endif %}

###

About {{ company_name }}
{{ company_description }}

Media Contact:
{{ media_contact_email }}
"""
        return Template(template).render(**property_data)


class LinkedInService:
    """
    LinkedIn posting and outreach service

    Note: LinkedIn automation violates their ToS. This service provides
    templates and guidance for manual posting, or can integrate with
    official LinkedIn Marketing API for company pages (requires approval).
    """

    def __init__(self):
        self.dry_run = True  # Default to manual mode

    def get_post_templates(self, property_data: Dict) -> List[Dict]:
        """Get LinkedIn post templates"""
        return [
            {
                'type': 'announcement',
                'title': 'Initial Announcement',
                'content': f"""🏗️ Unique Data Center Development Opportunity in Louisiana

We're marketing a {property_data.get('acreage', '1,503')}-acre site in St. Tammany Parish, LA with exceptional infrastructure for hyperscale data center or AI-compute development:

⚡ 500 kV Entergy transmission line ON-SITE
☀️ 350 MW utility-scale solar project in MISO queue
📍 18 miles north of I-12 near Covington

The combination of on-site high-voltage power and renewable energy potential makes this a rare find for organizations planning significant compute infrastructure.

Interested? Contact us at {', '.join(property_data.get('contact_emails', ['mpalmisano1991@gmail.com']))}

#DataCenter #Infrastructure #RealEstate #Louisiana #AI #CloudComputing #Hyperscale""",
                'hashtags': ['DataCenter', 'Infrastructure', 'RealEstate', 'Louisiana', 'AI', 'CloudComputing']
            },
            {
                'type': 'industry_insight',
                'title': 'Industry Insight Post',
                'content': f"""The data center industry is facing unprecedented demand, and site selection has never been more critical.

Power availability is the #1 constraint for new developments. That's why sites with existing high-voltage infrastructure are so valuable.

We're working with a {property_data.get('acreage', '1,503')}-acre site in Louisiana that has a 500 kV transmission line running directly through the property - a rare advantage that can significantly accelerate development timelines.

Combined with a 350 MW solar project already in the MISO interconnection queue, this site offers both the power capacity and renewable energy access that today's hyperscalers and AI companies require.

For site selection professionals and infrastructure developers - would love to connect and share more details.

#DataCenterDevelopment #SiteSelection #PowerInfrastructure #RenewableEnergy""",
                'hashtags': ['DataCenterDevelopment', 'SiteSelection', 'PowerInfrastructure', 'RenewableEnergy']
            },
            {
                'type': 'direct_outreach',
                'title': 'InMail/Connection Message Template',
                'content': f"""Hi {{{{first_name}}}},

I noticed your role in {{{{their_role}}}} at {{{{company_name}}}} and wanted to reach out about a data center development opportunity that might be relevant.

We're marketing a {property_data.get('acreage', '1,503')}-acre site in Louisiana with a 500 kV transmission line on-site and a 350 MW solar project in the MISO queue.

Would you be open to a brief conversation or would you be able to point me to the right person on your site selection team?

Best regards""",
                'hashtags': []
            }
        ]

    def get_target_searches(self) -> List[str]:
        """Get LinkedIn search queries for finding prospects"""
        return [
            '"site selection" "data center"',
            '"real estate" "data center" VP OR Director',
            '"infrastructure development" hyperscale',
            '"land acquisition" "data center"',
            '"Equinix" OR "Digital Realty" OR "QTS" site selection',
            '"AWS" OR "Google" OR "Microsoft" "data center" real estate',
            '"Vantage" OR "EdgeCore" OR "Stack" development',
            '"colocation" VP development',
            '"private equity" "digital infrastructure"',
            'CIO "data center" strategy',
        ]


def get_forum_service() -> ForumPoster:
    """Get forum poster service"""
    return ForumPoster()


def get_reddit_service(dry_run: bool = False) -> RedditService:
    """Get configured Reddit service"""
    service = RedditService()
    service.dry_run = dry_run
    return service


def get_linkedin_service() -> LinkedInService:
    """Get LinkedIn service"""
    return LinkedInService()
