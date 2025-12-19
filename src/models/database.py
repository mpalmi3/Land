"""
Database models for the Datacenter Prospect Outreach System
"""
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Enum, Float, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import enum
import os

Base = declarative_base()

# Database path
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data', 'outreach.db')


class ProspectCategory(enum.Enum):
    HYPERSCALER = "hyperscaler"
    COLOCATION = "colocation"
    DC_DEVELOPER = "dc_developer"
    PRIVATE_EQUITY = "private_equity"
    TELECOM = "telecom"
    DC_BROKER = "dc_broker"
    ENTERPRISE = "enterprise"
    OTHER = "other"


class ProspectStatus(enum.Enum):
    NEW = "new"
    CONTACTED = "contacted"
    RESPONDED = "responded"
    INTERESTED = "interested"
    NOT_INTERESTED = "not_interested"
    IN_NEGOTIATION = "in_negotiation"
    CLOSED = "closed"


class OutreachChannel(enum.Enum):
    EMAIL = "email"
    LINKEDIN = "linkedin"
    REDDIT = "reddit"
    FORUM = "forum"
    PHONE = "phone"
    OTHER = "other"


class OutreachStatus(enum.Enum):
    PENDING = "pending"
    SENT = "sent"
    DELIVERED = "delivered"
    OPENED = "opened"
    CLICKED = "clicked"
    REPLIED = "replied"
    BOUNCED = "bounced"
    FAILED = "failed"


class Company(Base):
    """Companies that are potential prospects"""
    __tablename__ = 'companies'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False, unique=True)
    category = Column(String(50), nullable=False)
    website = Column(String(500))
    linkedin_url = Column(String(500))
    description = Column(Text)
    headquarters = Column(String(255))
    estimated_size = Column(String(50))  # e.g., "10,000+", "1,000-5,000"
    dc_footprint = Column(Text)  # Known datacenter locations/capacity
    expansion_news = Column(Text)  # Recent expansion announcements
    priority_score = Column(Integer, default=50)  # 1-100, higher = more likely to buy
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    contacts = relationship("Contact", back_populates="company")


class Contact(Base):
    """Individual contacts at prospect companies"""
    __tablename__ = 'contacts'

    id = Column(Integer, primary_key=True)
    company_id = Column(Integer, ForeignKey('companies.id'))
    first_name = Column(String(100))
    last_name = Column(String(100))
    title = Column(String(255))
    email = Column(String(255))
    phone = Column(String(50))
    linkedin_url = Column(String(500))
    is_decision_maker = Column(Boolean, default=False)
    status = Column(String(50), default=ProspectStatus.NEW.value)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    company = relationship("Company", back_populates="contacts")
    outreach_history = relationship("OutreachLog", back_populates="contact")

    @property
    def full_name(self):
        return f"{self.first_name or ''} {self.last_name or ''}".strip()


class Campaign(Base):
    """Outreach campaigns"""
    __tablename__ = 'campaigns'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    channel = Column(String(50), nullable=False)  # email, linkedin, reddit, etc.
    template_id = Column(Integer, ForeignKey('templates.id'))
    target_categories = Column(JSON)  # List of ProspectCategory values to target
    is_active = Column(Boolean, default=True)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    daily_limit = Column(Integer, default=50)  # Max outreach per day
    follow_up_days = Column(Integer, default=7)  # Days before follow-up
    max_follow_ups = Column(Integer, default=3)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    template = relationship("Template", back_populates="campaigns")
    outreach_logs = relationship("OutreachLog", back_populates="campaign")

    # Stats (calculated)
    @property
    def total_sent(self):
        return len([log for log in self.outreach_logs if log.status != OutreachStatus.PENDING.value])

    @property
    def total_responses(self):
        return len([log for log in self.outreach_logs if log.status == OutreachStatus.REPLIED.value])


class Template(Base):
    """Email and message templates"""
    __tablename__ = 'templates'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    channel = Column(String(50), nullable=False)  # email, linkedin, reddit, etc.
    subject = Column(String(500))  # For emails
    body = Column(Text, nullable=False)
    is_follow_up = Column(Boolean, default=False)
    follow_up_sequence = Column(Integer, default=0)  # 0 = initial, 1 = first follow-up, etc.
    variables = Column(JSON)  # List of template variables like {company_name}, {contact_name}
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    campaigns = relationship("Campaign", back_populates="template")


class OutreachLog(Base):
    """Log of all outreach attempts"""
    __tablename__ = 'outreach_logs'

    id = Column(Integer, primary_key=True)
    contact_id = Column(Integer, ForeignKey('contacts.id'))
    campaign_id = Column(Integer, ForeignKey('campaigns.id'))
    channel = Column(String(50), nullable=False)
    status = Column(String(50), default=OutreachStatus.PENDING.value)
    subject = Column(String(500))
    message_body = Column(Text)
    sent_at = Column(DateTime)
    opened_at = Column(DateTime)
    clicked_at = Column(DateTime)
    replied_at = Column(DateTime)
    reply_content = Column(Text)
    is_follow_up = Column(Boolean, default=False)
    follow_up_number = Column(Integer, default=0)
    error_message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    contact = relationship("Contact", back_populates="outreach_history")
    campaign = relationship("Campaign", back_populates="outreach_logs")


class ForumPost(Base):
    """Posts made to forums/Reddit/etc."""
    __tablename__ = 'forum_posts'

    id = Column(Integer, primary_key=True)
    platform = Column(String(50), nullable=False)  # reddit, datacenterfrontier, etc.
    subreddit_or_forum = Column(String(255))
    title = Column(String(500))
    body = Column(Text)
    url = Column(String(1000))
    post_id = Column(String(255))  # External ID from the platform
    status = Column(String(50), default="draft")  # draft, posted, removed
    posted_at = Column(DateTime)
    views = Column(Integer, default=0)
    upvotes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)


class LandProperty(Base):
    """Details about the land being marketed"""
    __tablename__ = 'land_properties'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    address = Column(Text)
    city = Column(String(100))
    state = Column(String(50))
    country = Column(String(100), default="USA")
    zip_code = Column(String(20))
    acreage = Column(Float)
    zoning = Column(String(100))
    power_available = Column(String(255))  # e.g., "100MW available within 1 mile"
    fiber_available = Column(Boolean, default=False)
    water_available = Column(Boolean, default=False)
    price_per_acre = Column(Float)
    total_price = Column(Float)
    description = Column(Text)
    key_features = Column(JSON)  # List of selling points
    images = Column(JSON)  # List of image URLs
    documents = Column(JSON)  # List of document URLs (surveys, environmental, etc.)
    contact_email = Column(String(255))
    contact_phone = Column(String(50))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Analytics(Base):
    """Daily analytics snapshots"""
    __tablename__ = 'analytics'

    id = Column(Integer, primary_key=True)
    date = Column(DateTime, nullable=False)
    emails_sent = Column(Integer, default=0)
    emails_opened = Column(Integer, default=0)
    emails_replied = Column(Integer, default=0)
    linkedin_messages = Column(Integer, default=0)
    forum_posts = Column(Integer, default=0)
    new_prospects = Column(Integer, default=0)
    prospects_responded = Column(Integer, default=0)
    prospects_interested = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)


def init_db():
    """Initialize the database"""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    engine = create_engine(f'sqlite:///{DB_PATH}')
    Base.metadata.create_all(engine)
    return engine


def get_session():
    """Get a database session"""
    engine = create_engine(f'sqlite:///{DB_PATH}')
    Session = sessionmaker(bind=engine)
    return Session()
