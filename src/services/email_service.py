"""
Email Outreach Service
Handles sending emails via SMTP or email service APIs
"""
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
import os
from typing import Optional, List, Dict
from jinja2 import Template
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmailService:
    """Service for sending outreach emails"""

    def __init__(self, config: Dict):
        """
        Initialize email service with configuration

        Config options:
        - smtp_server: SMTP server address
        - smtp_port: SMTP port (587 for TLS, 465 for SSL)
        - username: Email account username
        - password: Email account password (or app password)
        - from_email: From email address
        - from_name: From display name
        - reply_to: Reply-to email addresses (list)
        - use_ssl: Use SSL instead of TLS
        """
        self.smtp_server = config.get('smtp_server', 'smtp.gmail.com')
        self.smtp_port = config.get('smtp_port', 587)
        self.username = config.get('username')
        self.password = config.get('password')
        self.from_email = config.get('from_email')
        self.from_name = config.get('from_name', '')
        self.reply_to = config.get('reply_to', ['mpalmisano1991@gmail.com', 'sp@funolio.com'])
        self.use_ssl = config.get('use_ssl', False)
        self.dry_run = config.get('dry_run', False)  # For testing without sending

    def render_template(self, template_str: str, variables: Dict) -> str:
        """Render a template with variables"""
        template = Template(template_str)
        return template.render(**variables)

    def send_email(
        self,
        to_email: str,
        subject: str,
        body: str,
        is_html: bool = False,
        attachments: Optional[List[str]] = None,
        cc: Optional[List[str]] = None,
        bcc: Optional[List[str]] = None,
    ) -> Dict:
        """
        Send an email

        Returns:
            Dict with 'success', 'message', and optionally 'error'
        """
        if self.dry_run:
            logger.info(f"[DRY RUN] Would send email to: {to_email}")
            logger.info(f"[DRY RUN] Subject: {subject}")
            logger.info(f"[DRY RUN] Body preview: {body[:200]}...")
            return {
                'success': True,
                'message': 'Dry run - email not sent',
                'dry_run': True
            }

        if not self.username or not self.password:
            return {
                'success': False,
                'message': 'Email credentials not configured',
                'error': 'Missing SMTP credentials'
            }

        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = f"{self.from_name} <{self.from_email}>" if self.from_name else self.from_email
            msg['To'] = to_email

            if cc:
                msg['Cc'] = ', '.join(cc)
            if self.reply_to:
                msg['Reply-To'] = ', '.join(self.reply_to)

            # Attach body
            if is_html:
                msg.attach(MIMEText(body, 'html'))
            else:
                msg.attach(MIMEText(body, 'plain'))

            # Attach files
            if attachments:
                for filepath in attachments:
                    if os.path.exists(filepath):
                        with open(filepath, 'rb') as f:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(f.read())
                            encoders.encode_base64(part)
                            part.add_header(
                                'Content-Disposition',
                                f'attachment; filename={os.path.basename(filepath)}'
                            )
                            msg.attach(part)

            # Send email
            recipients = [to_email]
            if cc:
                recipients.extend(cc)
            if bcc:
                recipients.extend(bcc)

            if self.use_ssl:
                context = ssl.create_default_context()
                with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port, context=context) as server:
                    server.login(self.username, self.password)
                    server.sendmail(self.from_email, recipients, msg.as_string())
            else:
                with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                    server.starttls()
                    server.login(self.username, self.password)
                    server.sendmail(self.from_email, recipients, msg.as_string())

            logger.info(f"Email sent successfully to {to_email}")
            return {
                'success': True,
                'message': f'Email sent to {to_email}',
                'sent_at': datetime.utcnow().isoformat()
            }

        except smtplib.SMTPAuthenticationError as e:
            logger.error(f"SMTP Authentication failed: {e}")
            return {
                'success': False,
                'message': 'Authentication failed',
                'error': str(e)
            }
        except smtplib.SMTPException as e:
            logger.error(f"SMTP error: {e}")
            return {
                'success': False,
                'message': 'Failed to send email',
                'error': str(e)
            }
        except Exception as e:
            logger.error(f"Error sending email: {e}")
            return {
                'success': False,
                'message': 'Unexpected error',
                'error': str(e)
            }

    def send_outreach_email(
        self,
        contact_name: str,
        contact_email: str,
        company_name: str,
        template: Dict,
        property_data: Dict,
        custom_variables: Optional[Dict] = None
    ) -> Dict:
        """
        Send a templated outreach email

        Args:
            contact_name: Recipient's name
            contact_email: Recipient's email
            company_name: Company name
            template: Template dict with 'subject' and 'body'
            property_data: Dict with property information
            custom_variables: Additional template variables
        """
        # Merge all variables
        variables = {
            'contact_name': contact_name,
            'contact_first_name': contact_name.split()[0] if contact_name else 'there',
            'contact_email': contact_email,
            'company_name': company_name,
            **property_data,
            **(custom_variables or {})
        }

        # Render subject and body
        subject = self.render_template(template['subject'], variables)
        body = self.render_template(template['body'], variables)

        return self.send_email(
            to_email=contact_email,
            subject=subject,
            body=body,
            is_html='<html>' in body.lower()
        )

    def send_bulk_emails(
        self,
        recipients: List[Dict],
        template: Dict,
        property_data: Dict,
        delay_seconds: int = 5
    ) -> List[Dict]:
        """
        Send emails to multiple recipients with delay

        Args:
            recipients: List of dicts with 'name', 'email', 'company'
            template: Email template
            property_data: Property information
            delay_seconds: Delay between emails to avoid rate limits
        """
        import time
        results = []

        for recipient in recipients:
            result = self.send_outreach_email(
                contact_name=recipient.get('name', ''),
                contact_email=recipient['email'],
                company_name=recipient.get('company', ''),
                template=template,
                property_data=property_data
            )
            result['recipient'] = recipient['email']
            results.append(result)

            if delay_seconds > 0 and recipient != recipients[-1]:
                time.sleep(delay_seconds)

        return results

    def validate_email(self, email: str) -> bool:
        """Basic email validation"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))


class GmailService(EmailService):
    """Gmail-specific email service using App Passwords"""

    def __init__(self, username: str, app_password: str, from_name: str = ''):
        super().__init__({
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'username': username,
            'password': app_password,
            'from_email': username,
            'from_name': from_name,
            'reply_to': ['mpalmisano1991@gmail.com', 'sp@funolio.com'],
            'use_ssl': False
        })


class OutlookService(EmailService):
    """Outlook/Office365 email service"""

    def __init__(self, username: str, password: str, from_name: str = ''):
        super().__init__({
            'smtp_server': 'smtp.office365.com',
            'smtp_port': 587,
            'username': username,
            'password': password,
            'from_email': username,
            'from_name': from_name,
            'reply_to': ['mpalmisano1991@gmail.com', 'sp@funolio.com'],
            'use_ssl': False
        })


# Helper function to get email service from environment
def get_email_service(dry_run: bool = False) -> EmailService:
    """
    Get configured email service from environment variables

    Environment variables:
    - EMAIL_PROVIDER: 'gmail', 'outlook', or 'custom'
    - EMAIL_USERNAME: Email account username
    - EMAIL_PASSWORD: Password or app password
    - EMAIL_FROM_NAME: Display name
    - SMTP_SERVER: (for custom) SMTP server
    - SMTP_PORT: (for custom) SMTP port
    """
    from dotenv import load_dotenv
    load_dotenv()

    provider = os.getenv('EMAIL_PROVIDER', 'gmail')
    username = os.getenv('EMAIL_USERNAME')
    password = os.getenv('EMAIL_PASSWORD')
    from_name = os.getenv('EMAIL_FROM_NAME', '')

    if provider == 'gmail':
        service = GmailService(username, password, from_name)
    elif provider == 'outlook':
        service = OutlookService(username, password, from_name)
    else:
        service = EmailService({
            'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
            'smtp_port': int(os.getenv('SMTP_PORT', 587)),
            'username': username,
            'password': password,
            'from_email': username,
            'from_name': from_name,
            'reply_to': ['mpalmisano1991@gmail.com', 'sp@funolio.com']
        })

    service.dry_run = dry_run
    return service
