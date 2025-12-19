"""
Email Templates for Datacenter Land Outreach

These templates are designed for reaching out to datacenter developers,
hyperscalers, colocation providers, and other potential prospects.

Variables available:
- {{contact_name}} - Full name of the contact
- {{contact_first_name}} - First name only
- {{company_name}} - Company name
- {{property_name}} - Name of the property
- {{acreage}} - Property acreage
- {{location}} - Property location
- {{power_description}} - Power availability description
- {{solar_description}} - Solar project description
"""

# ============================================================================
# INITIAL OUTREACH TEMPLATES
# ============================================================================

INITIAL_OUTREACH_TEMPLATE = {
    'name': 'Initial Outreach - Professional',
    'subject': '{{acreage}}-Acre Site with 500kV On-Site Transmission - {{location}}',
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

I'm reaching out regarding a large-scale property in St. Tammany Parish, Louisiana, approximately 18 miles north of Interstate-12 near Covington. The tract includes 1,503 contiguous acres with an on-site 500 kV-class (nominal 545 kV) Entergy transmission line, offering a rare opportunity for high-capacity data center or AI-compute development.

Key highlights:
• 1,503 contiguous acres available
• 500 kV transmission line directly on-site (not adjacent - ON the property)
• 350 MW utility-scale solar project advanced through MISO Generator Interconnection Queue
• Entergy Louisiana service territory with competitive industrial rates
• St. Tammany Parish offers favorable business climate and incentives

The property has been part of a 350 MW utility-scale solar project that has advanced several years through the MISO Generator Interconnection Queue, which may provide a potential renewable-energy advantage depending on future participation.

I would be happy to provide additional details, including a brief overview document, site surveys, and information about Louisiana's datacenter incentive programs.

If this is of interest to your site-selection or infrastructure team, please feel free to reach out.

Best regards,

Contact:
mpalmisano1991@gmail.com
sp@funolio.com
"""
}

INITIAL_OUTREACH_HYPERSCALER = {
    'name': 'Initial Outreach - Hyperscaler Focus',
    'subject': 'Hyperscale-Ready Site: 1,503 Acres with 500kV On-Site Power - Louisiana',
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

I wanted to bring to your attention a site that addresses two of the biggest challenges in hyperscale datacenter development: power availability and scale.

**The Property:**
• 1,503 contiguous acres in St. Tammany Parish, Louisiana
• 500 kV-class Entergy transmission line running directly through the property
• 18 miles north of I-12 near Covington

**Why This Matters:**
The on-site high-voltage transmission eliminates the typical 3-5 year timeline for major power infrastructure. Combined with Entergy Louisiana's industrial rate structure and Louisiana's datacenter incentive programs, this site offers a compelling value proposition for large-scale deployment.

**Renewable Energy Angle:**
A 350 MW utility-scale solar project has been advancing through the MISO Generator Interconnection Queue at this location for several years. This existing queue position could provide significant renewable energy advantages for sustainability commitments.

I understand {{company_name}}'s expansion needs are significant. If your site selection team is evaluating Gulf South locations, I'd welcome the opportunity to share our detailed property documentation.

Best regards,

Contact: mpalmisano1991@gmail.com | sp@funolio.com
"""
}

INITIAL_OUTREACH_DEVELOPER = {
    'name': 'Initial Outreach - DC Developer Focus',
    'subject': 'Development Opportunity: 1,503-Acre Site with On-Site 500kV - Louisiana',
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

As a datacenter developer, you understand that power is everything. I'm reaching out about a site that solves the power equation from day one.

**St. Tammany Parish, Louisiana - 1,503 Acres**

The differentiator: A 500 kV-class (545 kV nominal) Entergy transmission line runs directly through the property - not nearby, not adjacent, but on-site.

Additional advantages:
• 350 MW solar project with existing MISO interconnection queue position
• Entergy Louisiana service territory
• Louisiana's datacenter incentive programs (including sales tax exemptions)
• St. Tammany Parish economic development support
• 18 miles north of I-12, accessible location

For a developer looking to move quickly on a large-scale project, the existing high-voltage infrastructure significantly de-risks the power timeline.

Would {{company_name}} be interested in receiving our property documentation package?

Best regards,

Contact:
mpalmisano1991@gmail.com
sp@funolio.com
"""
}

INITIAL_OUTREACH_BROKER = {
    'name': 'Initial Outreach - Broker/Advisor',
    'subject': 'Datacenter-Ready Land Listing: 1,503 Acres with 500kV On-Site - Louisiana',
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

I'm reaching out to your datacenter advisory team regarding a property listing that may be relevant for your clients seeking sites with exceptional power infrastructure.

**Property Overview:**
• Location: St. Tammany Parish, Louisiana (18 miles north of I-12)
• Size: 1,503 contiguous acres
• Power: 500 kV-class Entergy transmission line on-site
• Renewable: 350 MW solar project in MISO interconnection queue

This combination of scale, power availability, and renewable energy potential makes this site particularly suited for hyperscale datacenter or AI-compute development.

If you have clients evaluating Gulf South locations, I would be happy to provide:
• Detailed property documentation
• Site surveys and environmental information
• Louisiana datacenter incentive program details
• Entergy Louisiana power availability documentation

Please feel free to reach out if this aligns with any active searches.

Best regards,

Contact:
mpalmisano1991@gmail.com
sp@funolio.com
"""
}

INITIAL_OUTREACH_PE = {
    'name': 'Initial Outreach - Private Equity/Infrastructure',
    'subject': 'Infrastructure Investment: Datacenter-Ready Land with On-Site 500kV Transmission',
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

I'm contacting {{company_name}}'s digital infrastructure team regarding an investment opportunity in the datacenter development space.

**The Asset:**
1,503 contiguous acres in St. Tammany Parish, Louisiana, with a 500 kV-class Entergy transmission line running directly through the property.

**Investment Thesis:**
• Power scarcity is the primary constraint for datacenter development
• Sites with existing high-voltage infrastructure command significant premiums
• This property eliminates typical 3-5 year power infrastructure timelines
• 350 MW solar project in MISO queue adds renewable energy optionality
• Louisiana offers attractive datacenter incentives

**Potential Strategies:**
• Direct development
• Joint venture with hyperscaler/colocation tenant
• Land-lease to datacenter developer
• Integrate with broader digital infrastructure portfolio

The Gulf South market is increasingly attractive as traditional markets face power and land constraints. This property offers a differentiated entry point.

If this aligns with {{company_name}}'s investment focus, I'd be happy to discuss further.

Best regards,

Contact:
mpalmisano1991@gmail.com
sp@funolio.com
"""
}

# ============================================================================
# FOLLOW-UP TEMPLATES
# ============================================================================

FOLLOW_UP_1 = {
    'name': 'Follow-up 1 - One Week',
    'subject': 'Re: {{acreage}}-Acre Site with 500kV On-Site Transmission',
    'is_follow_up': True,
    'follow_up_sequence': 1,
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

I wanted to follow up on my previous message regarding the 1,503-acre site in St. Tammany Parish, Louisiana with on-site 500 kV transmission.

I understand site selection decisions involve many stakeholders and considerations. If it would be helpful, I'd be happy to provide:

• A brief property overview document
• Aerial imagery and site maps
• Information about the 350 MW solar interconnection queue position
• Details on Louisiana's datacenter incentive programs

Even if the timing isn't right currently, I'd appreciate knowing if this type of opportunity is of interest for future planning.

Best regards,

Contact:
mpalmisano1991@gmail.com
sp@funolio.com
"""
}

FOLLOW_UP_2 = {
    'name': 'Follow-up 2 - Two Weeks',
    'subject': 'Re: Louisiana Datacenter Site - 500kV On-Site',
    'is_follow_up': True,
    'follow_up_sequence': 2,
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

I'm following up once more on the Louisiana property with on-site 500 kV transmission infrastructure.

Quick summary of what makes this site unique:
• 1,503 contiguous acres
• 500 kV transmission line directly on the property
• 350 MW solar project in MISO queue
• Louisiana datacenter incentives available

If this isn't relevant for {{company_name}} at this time, I'd appreciate a brief reply so I can update my records. Alternatively, if there's a better contact for site selection discussions, I'd welcome an introduction.

Thank you for your time.

Best regards,

Contact:
mpalmisano1991@gmail.com
sp@funolio.com
"""
}

FOLLOW_UP_3 = {
    'name': 'Follow-up 3 - Final',
    'subject': 'Final Note: Louisiana Datacenter Site',
    'is_follow_up': True,
    'follow_up_sequence': 3,
    'body': """Hello{% if contact_first_name %} {{contact_first_name}}{% endif %},

This will be my final follow-up regarding the 1,503-acre datacenter development site in Louisiana with on-site 500 kV transmission.

I understand you may be busy or this may not be a fit for {{company_name}}'s current needs. I'll leave this here for your reference:

• Location: St. Tammany Parish, Louisiana
• Size: 1,503 contiguous acres
• Power: 500 kV on-site transmission
• Renewable: 350 MW solar in MISO queue

Should your infrastructure needs change or if you'd like to discuss in the future, please feel free to reach out.

Best regards,

Contact:
mpalmisano1991@gmail.com
sp@funolio.com
"""
}

# ============================================================================
# ALL TEMPLATES
# ============================================================================

ALL_TEMPLATES = [
    INITIAL_OUTREACH_TEMPLATE,
    INITIAL_OUTREACH_HYPERSCALER,
    INITIAL_OUTREACH_DEVELOPER,
    INITIAL_OUTREACH_BROKER,
    INITIAL_OUTREACH_PE,
    FOLLOW_UP_1,
    FOLLOW_UP_2,
    FOLLOW_UP_3,
]


def get_template_for_category(category: str) -> dict:
    """Get the appropriate template for a prospect category"""
    category_templates = {
        'hyperscaler': INITIAL_OUTREACH_HYPERSCALER,
        'colocation': INITIAL_OUTREACH_DEVELOPER,
        'dc_developer': INITIAL_OUTREACH_DEVELOPER,
        'private_equity': INITIAL_OUTREACH_PE,
        'dc_broker': INITIAL_OUTREACH_BROKER,
        'telecom': INITIAL_OUTREACH_TEMPLATE,
        'enterprise': INITIAL_OUTREACH_TEMPLATE,
        'other': INITIAL_OUTREACH_TEMPLATE,
    }
    return category_templates.get(category, INITIAL_OUTREACH_TEMPLATE)


def get_follow_up_template(sequence: int) -> dict:
    """Get follow-up template by sequence number"""
    follow_ups = {
        1: FOLLOW_UP_1,
        2: FOLLOW_UP_2,
        3: FOLLOW_UP_3,
    }
    return follow_ups.get(sequence, FOLLOW_UP_3)
