"""
Pre-populated datacenter prospect companies database
This contains researched companies actively developing or acquiring datacenter sites
"""

PROSPECT_COMPANIES = [
    # ==================== HYPERSCALERS ====================
    {
        "name": "Amazon Web Services (AWS)",
        "category": "hyperscaler",
        "website": "https://aws.amazon.com",
        "linkedin_url": "https://www.linkedin.com/company/amazon-web-services/",
        "description": "World's largest cloud provider. Constantly expanding datacenter footprint globally. Known for large land purchases (100+ acres).",
        "headquarters": "Seattle, WA",
        "estimated_size": "100,000+",
        "dc_footprint": "30+ regions globally, 100+ availability zones. Major US presence in Virginia, Ohio, Oregon.",
        "expansion_news": "Announced $150B+ infrastructure investment through 2030. Actively seeking sites in Southeast US.",
        "priority_score": 95,
        "contacts": [
            {"title": "Global Real Estate & Site Selection", "email_pattern": "aws-site-selection@amazon.com", "department": "Real Estate"},
            {"title": "Infrastructure Development", "email_pattern": "aws-infrastructure@amazon.com", "department": "Infrastructure"},
        ]
    },
    {
        "name": "Google Cloud",
        "category": "hyperscaler",
        "website": "https://cloud.google.com",
        "linkedin_url": "https://www.linkedin.com/company/google-cloud/",
        "description": "Major cloud provider with aggressive expansion plans. Focus on sustainability and renewable energy.",
        "headquarters": "Mountain View, CA",
        "estimated_size": "100,000+",
        "dc_footprint": "35+ regions, data centers in 20+ countries. Major US facilities in Council Bluffs, The Dalles, Lenoir.",
        "expansion_news": "Committed $9.5B in US investments for 2024. Seeking sites with renewable energy access.",
        "priority_score": 95,
        "contacts": [
            {"title": "Data Center Site Selection", "email_pattern": "dc-realestate@google.com", "department": "Real Estate"},
            {"title": "Global Infrastructure", "email_pattern": "cloud-infrastructure@google.com", "department": "Infrastructure"},
        ]
    },
    {
        "name": "Microsoft Azure",
        "category": "hyperscaler",
        "website": "https://azure.microsoft.com",
        "linkedin_url": "https://www.linkedin.com/company/microsoft/",
        "description": "Second largest cloud provider. Massive datacenter expansion for AI/Azure workloads.",
        "headquarters": "Redmond, WA",
        "estimated_size": "200,000+",
        "dc_footprint": "60+ regions announced, largest global footprint of any cloud provider.",
        "expansion_news": "Announced $50B annual infrastructure spend. Actively acquiring land for AI datacenters.",
        "priority_score": 95,
        "contacts": [
            {"title": "Cloud Infrastructure Real Estate", "email_pattern": "dcrealestate@microsoft.com", "department": "Real Estate"},
            {"title": "Datacenter Site Selection", "email_pattern": "azsiteselect@microsoft.com", "department": "Site Selection"},
        ]
    },
    {
        "name": "Meta Platforms",
        "category": "hyperscaler",
        "website": "https://about.meta.com",
        "linkedin_url": "https://www.linkedin.com/company/meta/",
        "description": "Major datacenter builder for AI training and social media infrastructure. Prefers owned facilities.",
        "headquarters": "Menlo Park, CA",
        "estimated_size": "80,000+",
        "dc_footprint": "Large facilities in Prineville, Lulea, Altoona, Fort Worth. 18+ datacenters globally.",
        "expansion_news": "Building massive AI training facilities. Announced $37B infrastructure investment for 2024.",
        "priority_score": 90,
        "contacts": [
            {"title": "Global Data Center Real Estate", "email_pattern": "dc-realestate@meta.com", "department": "Real Estate"},
            {"title": "Infrastructure Site Selection", "email_pattern": "infrastructure@fb.com", "department": "Infrastructure"},
        ]
    },
    {
        "name": "Apple",
        "category": "hyperscaler",
        "website": "https://www.apple.com",
        "linkedin_url": "https://www.linkedin.com/company/apple/",
        "description": "Builds owned datacenters for iCloud and services. Strong focus on renewable energy.",
        "headquarters": "Cupertino, CA",
        "estimated_size": "150,000+",
        "dc_footprint": "Major facilities in Maiden NC, Mesa AZ, Reno NV, Prineville OR.",
        "expansion_news": "Expanding AI capabilities requires additional datacenter capacity.",
        "priority_score": 85,
        "contacts": [
            {"title": "Data Center Real Estate", "email_pattern": "dc-sites@apple.com", "department": "Real Estate"},
        ]
    },
    {
        "name": "Oracle Cloud",
        "category": "hyperscaler",
        "website": "https://www.oracle.com/cloud/",
        "linkedin_url": "https://www.linkedin.com/company/oracle/",
        "description": "Rapidly expanding cloud infrastructure. Aggressive AI datacenter buildout.",
        "headquarters": "Austin, TX",
        "estimated_size": "150,000+",
        "dc_footprint": "40+ cloud regions. Recent expansion in Nashville, Marseille, Singapore.",
        "expansion_news": "Announced plans for 100+ new datacenters. Focus on AI and sovereign cloud.",
        "priority_score": 88,
        "contacts": [
            {"title": "Cloud Infrastructure Development", "email_pattern": "oci-infrastructure@oracle.com", "department": "Infrastructure"},
            {"title": "Real Estate & Site Selection", "email_pattern": "realestate@oracle.com", "department": "Real Estate"},
        ]
    },

    # ==================== COLOCATION PROVIDERS ====================
    {
        "name": "Equinix",
        "category": "colocation",
        "website": "https://www.equinix.com",
        "linkedin_url": "https://www.linkedin.com/company/equinix/",
        "description": "World's largest colocation provider and REIT. Premium interconnection facilities.",
        "headquarters": "Redwood City, CA",
        "estimated_size": "12,000+",
        "dc_footprint": "250+ datacenters in 70+ metros across 32 countries.",
        "expansion_news": "Continuous expansion. $2B+ annual capex. Focused on xScale hyperscale JVs.",
        "priority_score": 90,
        "contacts": [
            {"title": "Global Real Estate", "email_pattern": "realestate@equinix.com", "department": "Real Estate"},
            {"title": "Site Selection & Development", "email_pattern": "development@equinix.com", "department": "Development"},
        ]
    },
    {
        "name": "Digital Realty",
        "category": "colocation",
        "website": "https://www.digitalrealty.com",
        "linkedin_url": "https://www.linkedin.com/company/digital-realty/",
        "description": "Major datacenter REIT. Large portfolio of powered shell and colocation.",
        "headquarters": "Austin, TX",
        "estimated_size": "4,000+",
        "dc_footprint": "300+ facilities across 50+ metros in 25+ countries.",
        "expansion_news": "Active land banking strategy. Focus on hyperscale development.",
        "priority_score": 90,
        "contacts": [
            {"title": "Development & Acquisitions", "email_pattern": "acquisitions@digitalrealty.com", "department": "Acquisitions"},
            {"title": "Real Estate Development", "email_pattern": "development@digitalrealty.com", "department": "Development"},
        ]
    },
    {
        "name": "QTS Data Centers",
        "category": "colocation",
        "website": "https://www.qtsdatacenters.com",
        "linkedin_url": "https://www.linkedin.com/company/qts-data-centers/",
        "description": "Major hyperscale datacenter provider. Owned by Blackstone.",
        "headquarters": "Overland Park, KS",
        "estimated_size": "2,500+",
        "dc_footprint": "Major campuses in Atlanta, Chicago, Dallas, Phoenix, Richmond.",
        "expansion_news": "Backed by Blackstone. Aggressive expansion with focus on AI-ready facilities.",
        "priority_score": 88,
        "contacts": [
            {"title": "Real Estate & Site Selection", "email_pattern": "realestate@qtsdatacenters.com", "department": "Real Estate"},
            {"title": "Development", "email_pattern": "development@qtsdatacenters.com", "department": "Development"},
        ]
    },
    {
        "name": "CyrusOne",
        "category": "colocation",
        "website": "https://www.cyrusone.com",
        "linkedin_url": "https://www.linkedin.com/company/cyrusone/",
        "description": "Enterprise and hyperscale colocation. Owned by KKR/GIP.",
        "headquarters": "Dallas, TX",
        "estimated_size": "1,500+",
        "dc_footprint": "50+ facilities in North America and Europe.",
        "expansion_news": "Significant investment from KKR. Expanding hyperscale capacity.",
        "priority_score": 85,
        "contacts": [
            {"title": "Real Estate Development", "email_pattern": "development@cyrusone.com", "department": "Development"},
            {"title": "Site Selection", "email_pattern": "siteselection@cyrusone.com", "department": "Site Selection"},
        ]
    },
    {
        "name": "CoreSite Realty",
        "category": "colocation",
        "website": "https://www.coresite.com",
        "linkedin_url": "https://www.linkedin.com/company/coresite/",
        "description": "Network-dense colocation. Owned by American Tower.",
        "headquarters": "Denver, CO",
        "estimated_size": "1,000+",
        "dc_footprint": "25+ facilities in major US markets including LA, Denver, DC, Boston.",
        "expansion_news": "Backed by American Tower. Expanding in key markets.",
        "priority_score": 82,
        "contacts": [
            {"title": "Real Estate Development", "email_pattern": "development@coresite.com", "department": "Development"},
        ]
    },
    {
        "name": "DataBank",
        "category": "colocation",
        "website": "https://www.databank.com",
        "linkedin_url": "https://www.linkedin.com/company/databank/",
        "description": "Edge colocation provider. DigitalBridge portfolio company.",
        "headquarters": "Dallas, TX",
        "estimated_size": "1,000+",
        "dc_footprint": "65+ facilities across US. Focus on secondary markets.",
        "expansion_news": "Aggressive acquisition strategy. Expanding edge footprint.",
        "priority_score": 78,
        "contacts": [
            {"title": "Real Estate & Acquisitions", "email_pattern": "acquisitions@databank.com", "department": "Acquisitions"},
        ]
    },
    {
        "name": "Flexential",
        "category": "colocation",
        "website": "https://www.flexential.com",
        "linkedin_url": "https://www.linkedin.com/company/flexential/",
        "description": "Enterprise colocation and cloud services provider.",
        "headquarters": "Charlotte, NC",
        "estimated_size": "1,500+",
        "dc_footprint": "40+ facilities across US. Strong presence in Southeast.",
        "expansion_news": "Expanding in multiple markets. Focus on hybrid IT solutions.",
        "priority_score": 75,
        "contacts": [
            {"title": "Real Estate Development", "email_pattern": "realestate@flexential.com", "department": "Real Estate"},
        ]
    },

    # ==================== DC DEVELOPERS ====================
    {
        "name": "Vantage Data Centers",
        "category": "dc_developer",
        "website": "https://www.vantage-dc.com",
        "linkedin_url": "https://www.linkedin.com/company/vantage-data-centers/",
        "description": "Hyperscale datacenter developer. Focus on ground-up development.",
        "headquarters": "Denver, CO",
        "estimated_size": "1,000+",
        "dc_footprint": "Campuses in North America, EMEA, APAC. Major facilities in Phoenix, Ashburn, Montreal.",
        "expansion_news": "Backed by DigitalBridge. $15B+ development pipeline.",
        "priority_score": 90,
        "contacts": [
            {"title": "Land Acquisition", "email_pattern": "landacquisition@vantage-dc.com", "department": "Acquisitions"},
            {"title": "Site Development", "email_pattern": "development@vantage-dc.com", "department": "Development"},
        ]
    },
    {
        "name": "EdgeCore Digital Infrastructure",
        "category": "dc_developer",
        "website": "https://www.edgecore.com",
        "linkedin_url": "https://www.linkedin.com/company/edgecoredigital/",
        "description": "Hyperscale datacenter developer backed by Mount Elbert Capital.",
        "headquarters": "Denver, CO",
        "estimated_size": "200+",
        "dc_footprint": "Campuses in Mesa AZ, Reno NV, and expansion markets.",
        "expansion_news": "Actively acquiring land for new campuses. Focus on Western US.",
        "priority_score": 85,
        "contacts": [
            {"title": "Real Estate & Land Acquisition", "email_pattern": "realestate@edgecore.com", "department": "Real Estate"},
        ]
    },
    {
        "name": "Stack Infrastructure",
        "category": "dc_developer",
        "website": "https://www.stackinfra.com",
        "linkedin_url": "https://www.linkedin.com/company/stack-infrastructure/",
        "description": "Hyperscale datacenter developer. IPI Partners portfolio.",
        "headquarters": "Denver, CO",
        "estimated_size": "500+",
        "dc_footprint": "3GW+ development pipeline. Facilities in Atlanta, Dallas, Northern Virginia, Silicon Valley.",
        "expansion_news": "Massive expansion planned. $7.5B investment from IPI Partners.",
        "priority_score": 88,
        "contacts": [
            {"title": "Land Acquisition", "email_pattern": "acquisitions@stackinfra.com", "department": "Acquisitions"},
            {"title": "Development", "email_pattern": "development@stackinfra.com", "department": "Development"},
        ]
    },
    {
        "name": "Prime Data Centers",
        "category": "dc_developer",
        "website": "https://www.yourdataroom.com",
        "linkedin_url": "https://www.linkedin.com/company/prime-data-centers/",
        "description": "Build-to-suit hyperscale developer. Focus on Sacramento and Western markets.",
        "headquarters": "Sacramento, CA",
        "estimated_size": "200+",
        "dc_footprint": "Major campus in Sacramento. Expanding to additional markets.",
        "expansion_news": "Active land acquisition for new hyperscale campuses.",
        "priority_score": 80,
        "contacts": [
            {"title": "Real Estate", "email_pattern": "realestate@primedata.com", "department": "Real Estate"},
        ]
    },
    {
        "name": "Lincoln Rackhouse",
        "category": "dc_developer",
        "website": "https://www.lincolnrackhouse.com",
        "linkedin_url": "https://www.linkedin.com/company/lincoln-rackhouse/",
        "description": "Datacenter developer specializing in build-to-suit and powered shell.",
        "headquarters": "Dallas, TX",
        "estimated_size": "100+",
        "dc_footprint": "Projects across US including Texas, Georgia, Arizona.",
        "expansion_news": "Active development pipeline. Focus on Tier 2 markets.",
        "priority_score": 75,
        "contacts": [
            {"title": "Development", "email_pattern": "development@lincolnrackhouse.com", "department": "Development"},
        ]
    },
    {
        "name": "Compass Datacenters",
        "category": "dc_developer",
        "website": "https://www.compassdatacenters.com",
        "linkedin_url": "https://www.linkedin.com/company/compass-datacenters/",
        "description": "Build-to-suit datacenter developer with modular approach.",
        "headquarters": "Dallas, TX",
        "estimated_size": "300+",
        "dc_footprint": "Campuses across North America. Focus on rapid deployment.",
        "expansion_news": "Backed by RedBird Capital. Expanding campus portfolio.",
        "priority_score": 82,
        "contacts": [
            {"title": "Real Estate & Site Selection", "email_pattern": "realestate@compassdatacenters.com", "department": "Real Estate"},
        ]
    },
    {
        "name": "Aligned Data Centers",
        "category": "dc_developer",
        "website": "https://www.aligneddc.com",
        "linkedin_url": "https://www.linkedin.com/company/aligned-data-centers/",
        "description": "Adaptive colocation with patented cooling technology.",
        "headquarters": "Plano, TX",
        "estimated_size": "500+",
        "dc_footprint": "Facilities in Phoenix, Ashburn, Dallas, Chicago, Salt Lake City.",
        "expansion_news": "Rapid expansion for AI workloads. Focus on sustainability.",
        "priority_score": 83,
        "contacts": [
            {"title": "Site Selection", "email_pattern": "siteselection@aligneddc.com", "department": "Site Selection"},
        ]
    },
    {
        "name": "Yondr Group",
        "category": "dc_developer",
        "website": "https://www.yondrgroup.com",
        "linkedin_url": "https://www.linkedin.com/company/yondr-group/",
        "description": "Global hyperscale datacenter developer with integrated approach.",
        "headquarters": "London, UK / US offices",
        "estimated_size": "500+",
        "dc_footprint": "Projects across US, Europe, APAC. Major US developments.",
        "expansion_news": "Aggressive US expansion. $10B+ development pipeline.",
        "priority_score": 85,
        "contacts": [
            {"title": "US Development", "email_pattern": "us-development@yondrgroup.com", "department": "Development"},
        ]
    },

    # ==================== PRIVATE EQUITY / INFRASTRUCTURE FUNDS ====================
    {
        "name": "Blackstone Infrastructure",
        "category": "private_equity",
        "website": "https://www.blackstone.com/our-businesses/infrastructure/",
        "linkedin_url": "https://www.linkedin.com/company/blackstone/",
        "description": "World's largest alternative asset manager. Major datacenter investor (owns QTS).",
        "headquarters": "New York, NY",
        "estimated_size": "4,000+",
        "dc_footprint": "Owns QTS Data Centers. Invested $50B+ in datacenters.",
        "expansion_news": "Actively seeking datacenter investments. Focus on AI infrastructure.",
        "priority_score": 92,
        "contacts": [
            {"title": "Infrastructure Investment", "email_pattern": "infrastructure@blackstone.com", "department": "Infrastructure"},
            {"title": "Real Assets", "email_pattern": "realassets@blackstone.com", "department": "Real Assets"},
        ]
    },
    {
        "name": "KKR Infrastructure",
        "category": "private_equity",
        "website": "https://www.kkr.com/businesses/infrastructure",
        "linkedin_url": "https://www.linkedin.com/company/kkr/",
        "description": "Major PE firm with significant datacenter investments (CyrusOne, etc.).",
        "headquarters": "New York, NY",
        "estimated_size": "4,500+",
        "dc_footprint": "Owns CyrusOne and other datacenter assets.",
        "expansion_news": "Continues to invest in digital infrastructure. Seeking new opportunities.",
        "priority_score": 88,
        "contacts": [
            {"title": "Infrastructure Investments", "email_pattern": "infrastructure@kkr.com", "department": "Infrastructure"},
        ]
    },
    {
        "name": "Brookfield Infrastructure",
        "category": "private_equity",
        "website": "https://www.brookfield.com/our-businesses/infrastructure",
        "linkedin_url": "https://www.linkedin.com/company/brookfield-asset-management/",
        "description": "Major infrastructure investor with datacenter focus.",
        "headquarters": "Toronto, Canada",
        "estimated_size": "2,000+",
        "dc_footprint": "Owns Data4 and other datacenter platforms.",
        "expansion_news": "Active in datacenter M&A. Seeking platform investments.",
        "priority_score": 85,
        "contacts": [
            {"title": "Digital Infrastructure", "email_pattern": "digitalinfra@brookfield.com", "department": "Digital Infrastructure"},
        ]
    },
    {
        "name": "DigitalBridge",
        "category": "private_equity",
        "website": "https://www.digitalbridge.com",
        "linkedin_url": "https://www.linkedin.com/company/digitalbridge/",
        "description": "Digital infrastructure focused investment manager. Owns Vantage, DataBank, etc.",
        "headquarters": "Boca Raton, FL",
        "estimated_size": "500+",
        "dc_footprint": "Portfolio includes Vantage, DataBank, Scala, and other DC platforms.",
        "expansion_news": "Continued investment in datacenter platforms. Focus on AI infrastructure.",
        "priority_score": 90,
        "contacts": [
            {"title": "Investment Team", "email_pattern": "investments@digitalbridge.com", "department": "Investments"},
        ]
    },
    {
        "name": "Global Infrastructure Partners (GIP)",
        "category": "private_equity",
        "website": "https://www.global-infra.com",
        "linkedin_url": "https://www.linkedin.com/company/global-infrastructure-partners/",
        "description": "Major infrastructure fund with datacenter investments.",
        "headquarters": "New York, NY",
        "estimated_size": "500+",
        "dc_footprint": "Significant datacenter portfolio investments.",
        "expansion_news": "Active in datacenter sector. Seeking new platform opportunities.",
        "priority_score": 82,
        "contacts": [
            {"title": "Digital Infrastructure", "email_pattern": "digitalinfra@global-infra.com", "department": "Digital Infrastructure"},
        ]
    },
    {
        "name": "Stonepeak Partners",
        "category": "private_equity",
        "website": "https://www.stonepeak.com",
        "linkedin_url": "https://www.linkedin.com/company/stonepeak-infrastructure-partners/",
        "description": "Infrastructure-focused PE firm with datacenter investments.",
        "headquarters": "New York, NY",
        "estimated_size": "300+",
        "dc_footprint": "Multiple datacenter platform investments.",
        "expansion_news": "Active in digital infrastructure. Seeking datacenter opportunities.",
        "priority_score": 80,
        "contacts": [
            {"title": "Digital Infrastructure", "email_pattern": "digital@stonepeak.com", "department": "Digital Infrastructure"},
        ]
    },
    {
        "name": "TPG Rise Climate",
        "category": "private_equity",
        "website": "https://www.tpg.com/platforms/tpg-rise/climate",
        "linkedin_url": "https://www.linkedin.com/company/tpg-capital/",
        "description": "Climate-focused PE investing in sustainable infrastructure including datacenters.",
        "headquarters": "San Francisco, CA",
        "estimated_size": "1,000+",
        "dc_footprint": "Investments in sustainable datacenter infrastructure.",
        "expansion_news": "Focus on renewable-powered datacenters. Strong interest in solar-adjacent sites.",
        "priority_score": 85,
        "contacts": [
            {"title": "Climate Infrastructure", "email_pattern": "riseclimate@tpg.com", "department": "Rise Climate"},
        ]
    },
    {
        "name": "I Squared Capital",
        "category": "private_equity",
        "website": "https://www.isquaredcapital.com",
        "linkedin_url": "https://www.linkedin.com/company/isquaredcapital/",
        "description": "Infrastructure-focused PE with digital infrastructure investments.",
        "headquarters": "Miami, FL",
        "estimated_size": "200+",
        "dc_footprint": "Investments in datacenter and digital infrastructure.",
        "expansion_news": "Active in datacenter sector. Focus on high-growth markets.",
        "priority_score": 78,
        "contacts": [
            {"title": "Digital Infrastructure", "email_pattern": "digital@isquaredcapital.com", "department": "Digital Infrastructure"},
        ]
    },

    # ==================== TELECOM ====================
    {
        "name": "Lumen Technologies",
        "category": "telecom",
        "website": "https://www.lumen.com",
        "linkedin_url": "https://www.linkedin.com/company/laborlumen/",
        "description": "Major telecom with significant datacenter and network infrastructure.",
        "headquarters": "Monroe, LA",
        "estimated_size": "30,000+",
        "dc_footprint": "Extensive network of datacenters across US. Recently divested some assets.",
        "expansion_news": "Focusing on core network. May be interested in strategic locations.",
        "priority_score": 70,
        "contacts": [
            {"title": "Infrastructure & Real Estate", "email_pattern": "realestate@lumen.com", "department": "Real Estate"},
        ]
    },
    {
        "name": "Zayo Group",
        "category": "telecom",
        "website": "https://www.zayo.com",
        "linkedin_url": "https://www.linkedin.com/company/zayo-group/",
        "description": "Fiber network operator with datacenter connectivity focus.",
        "headquarters": "Boulder, CO",
        "estimated_size": "4,000+",
        "dc_footprint": "Extensive fiber network connecting to major datacenters.",
        "expansion_news": "May be interested in network PoP sites.",
        "priority_score": 65,
        "contacts": [
            {"title": "Network Development", "email_pattern": "network@zayo.com", "department": "Network"},
        ]
    },
    {
        "name": "Crown Castle",
        "category": "telecom",
        "website": "https://www.crowncastle.com",
        "linkedin_url": "https://www.linkedin.com/company/crown-castle/",
        "description": "Communications infrastructure provider. Fiber and small cells.",
        "headquarters": "Houston, TX",
        "estimated_size": "5,000+",
        "dc_footprint": "Extensive fiber network. Edge infrastructure.",
        "expansion_news": "Focus on fiber and edge. May be interested in strategic sites.",
        "priority_score": 60,
        "contacts": [
            {"title": "Real Estate", "email_pattern": "realestate@crowncastle.com", "department": "Real Estate"},
        ]
    },

    # ==================== DC BROKERS / ADVISORS ====================
    {
        "name": "JLL Data Center Solutions",
        "category": "dc_broker",
        "website": "https://www.jll.com/en/industries/data-centers",
        "linkedin_url": "https://www.linkedin.com/company/jll/",
        "description": "Leading datacenter real estate advisory. Represents both buyers and sellers.",
        "headquarters": "Chicago, IL",
        "estimated_size": "100,000+",
        "dc_footprint": "Advises on datacenter transactions globally.",
        "expansion_news": "Active in site selection for hyperscalers and enterprises.",
        "priority_score": 85,
        "contacts": [
            {"title": "Data Center Solutions", "email_pattern": "datacenters@jll.com", "department": "Data Centers"},
        ]
    },
    {
        "name": "CBRE Data Center Solutions",
        "category": "dc_broker",
        "website": "https://www.cbre.com/insights/books/global-data-center-trends-2024",
        "linkedin_url": "https://www.linkedin.com/company/cbre/",
        "description": "Major commercial real estate firm with dedicated datacenter practice.",
        "headquarters": "Dallas, TX",
        "estimated_size": "130,000+",
        "dc_footprint": "Global datacenter advisory and brokerage.",
        "expansion_news": "Active in site selection and land acquisition for DC clients.",
        "priority_score": 85,
        "contacts": [
            {"title": "Data Center Advisory", "email_pattern": "datacenters@cbre.com", "department": "Data Centers"},
        ]
    },
    {
        "name": "Cushman & Wakefield Data Center Advisory",
        "category": "dc_broker",
        "website": "https://www.cushmanwakefield.com/en/united-states/services/data-centers",
        "linkedin_url": "https://www.linkedin.com/company/cushman-&-wakefield/",
        "description": "Commercial real estate services with datacenter specialty.",
        "headquarters": "Chicago, IL",
        "estimated_size": "50,000+",
        "dc_footprint": "Datacenter site selection and advisory services.",
        "expansion_news": "Active datacenter practice group.",
        "priority_score": 82,
        "contacts": [
            {"title": "Data Center Advisory Group", "email_pattern": "datacenter.advisory@cushwake.com", "department": "Data Centers"},
        ]
    },
    {
        "name": "Newmark Knight Frank Data Centers",
        "category": "dc_broker",
        "website": "https://www.nmrk.com/services/data-center-solutions",
        "linkedin_url": "https://www.linkedin.com/company/newmark/",
        "description": "Commercial real estate firm with dedicated datacenter team.",
        "headquarters": "New York, NY",
        "estimated_size": "7,000+",
        "dc_footprint": "Datacenter leasing and land advisory.",
        "expansion_news": "Growing datacenter practice.",
        "priority_score": 78,
        "contacts": [
            {"title": "Data Center Solutions", "email_pattern": "datacenters@ngkf.com", "department": "Data Centers"},
        ]
    },
    {
        "name": "Colliers Data Center Advisory",
        "category": "dc_broker",
        "website": "https://www.colliers.com/en/services/data-center-solutions",
        "linkedin_url": "https://www.linkedin.com/company/colliers/",
        "description": "Global real estate services with datacenter specialty.",
        "headquarters": "Toronto, Canada",
        "estimated_size": "18,000+",
        "dc_footprint": "Datacenter site selection and tenant rep.",
        "expansion_news": "Active in datacenter transactions.",
        "priority_score": 75,
        "contacts": [
            {"title": "Data Center Advisory", "email_pattern": "datacenters@colliers.com", "department": "Data Centers"},
        ]
    },

    # ==================== EMERGING / AI-FOCUSED ====================
    {
        "name": "CoreWeave",
        "category": "dc_developer",
        "website": "https://www.coreweave.com",
        "linkedin_url": "https://www.linkedin.com/company/coreweave/",
        "description": "GPU cloud provider rapidly building AI-focused datacenters.",
        "headquarters": "Livingston, NJ",
        "estimated_size": "500+",
        "dc_footprint": "Rapidly expanding. Multiple facilities for AI/GPU workloads.",
        "expansion_news": "Raised $7.5B+. Aggressively acquiring land for AI datacenters.",
        "priority_score": 92,
        "contacts": [
            {"title": "Infrastructure & Real Estate", "email_pattern": "infrastructure@coreweave.com", "department": "Infrastructure"},
            {"title": "Site Selection", "email_pattern": "sites@coreweave.com", "department": "Site Selection"},
        ]
    },
    {
        "name": "Lambda Labs",
        "category": "dc_developer",
        "website": "https://lambdalabs.com",
        "linkedin_url": "https://www.linkedin.com/company/lambda-labs/",
        "description": "AI cloud computing company building GPU datacenter infrastructure.",
        "headquarters": "San Francisco, CA",
        "estimated_size": "200+",
        "dc_footprint": "GPU cloud facilities. Expanding capacity.",
        "expansion_news": "Growing rapidly to meet AI demand. Seeking additional capacity.",
        "priority_score": 80,
        "contacts": [
            {"title": "Infrastructure", "email_pattern": "infrastructure@lambdalabs.com", "department": "Infrastructure"},
        ]
    },
    {
        "name": "Applied Digital (APLD)",
        "category": "dc_developer",
        "website": "https://www.applieddigital.com",
        "linkedin_url": "https://www.linkedin.com/company/applied-digital-corporation/",
        "description": "AI datacenter developer and HPC hosting company.",
        "headquarters": "Dallas, TX",
        "estimated_size": "200+",
        "dc_footprint": "AI/HPC facilities in North Dakota, Texas. Expanding.",
        "expansion_news": "Major expansion plans. Focus on AI hosting.",
        "priority_score": 82,
        "contacts": [
            {"title": "Development", "email_pattern": "development@applieddigital.com", "department": "Development"},
        ]
    },
    {
        "name": "Crusoe Energy",
        "category": "dc_developer",
        "website": "https://www.crusoeenergy.com",
        "linkedin_url": "https://www.linkedin.com/company/crusoe-energy-systems/",
        "description": "AI cloud company with focus on sustainable energy sources.",
        "headquarters": "Denver, CO",
        "estimated_size": "400+",
        "dc_footprint": "Distributed facilities. Focus on energy-advantaged locations.",
        "expansion_news": "Expanding AI cloud capacity. Interest in renewable energy sites.",
        "priority_score": 85,
        "contacts": [
            {"title": "Site Development", "email_pattern": "sites@crusoeenergy.com", "department": "Development"},
        ]
    },
]

# Contact title patterns for researching specific decision makers
DECISION_MAKER_TITLES = [
    "VP Real Estate",
    "Vice President, Real Estate",
    "Director of Site Selection",
    "Head of Infrastructure",
    "VP Infrastructure Development",
    "Director of Data Center Development",
    "SVP Real Estate",
    "Chief Development Officer",
    "VP Land Acquisition",
    "Director of Land Acquisition",
    "VP Data Center Development",
    "Global Head of Real Estate",
    "Head of Site Selection",
    "Director of Corporate Real Estate",
    "VP Strategic Development",
    "Director of Infrastructure",
    "Head of Data Center Real Estate",
    "VP Development",
    "Chief Infrastructure Officer",
    "VP Corporate Development",
]

# LinkedIn search patterns for finding contacts
LINKEDIN_SEARCH_QUERIES = [
    '"site selection" "data center"',
    '"real estate" "data center" director',
    '"infrastructure development" "data center"',
    '"land acquisition" "data center"',
    '"datacenter" "VP real estate"',
    '"hyperscale" "site selection"',
    '"colocation" "development" director',
]
