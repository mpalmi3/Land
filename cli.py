#!/usr/bin/env python3
"""
Datacenter Prospect Outreach CLI

Command-line interface for managing datacenter land prospect outreach.
"""
import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown
from tabulate import tabulate
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.models import init_db, get_session, Company, Contact, Campaign, Template, OutreachLog
from src.services.outreach_manager import get_outreach_manager
from src.services.forum_service import get_forum_service, get_linkedin_service
from src.templates import ALL_TEMPLATES, ALL_REDDIT_TEMPLATES, LINKEDIN_ANNOUNCEMENT, PRESS_RELEASE

console = Console()


@click.group()
@click.option('--dry-run', is_flag=True, help='Run without actually sending emails/posts')
@click.pass_context
def cli(ctx, dry_run):
    """Datacenter Prospect Outreach System

    Manage automated outreach for your datacenter land opportunity.
    """
    ctx.ensure_object(dict)
    ctx.obj['dry_run'] = dry_run


@cli.command()
@click.pass_context
def init(ctx):
    """Initialize the database and load prospect data"""
    console.print("[bold blue]Initializing Datacenter Prospect Outreach System...[/bold blue]")

    # Initialize database
    init_db()
    console.print("✓ Database initialized")

    # Load prospect data
    manager = get_outreach_manager(dry_run=ctx.obj['dry_run'])
    manager.load_prospects_from_data()
    console.print("✓ Prospect companies loaded")

    # Set up the property
    property_data = {
        'name': 'St. Tammany Parish Datacenter Site',
        'address': 'St. Tammany Parish, Louisiana',
        'city': 'Covington',
        'state': 'Louisiana',
        'country': 'USA',
        'acreage': 1503,
        'power_available': '500 kV-class (545 kV nominal) Entergy transmission line on-site',
        'fiber_available': True,
        'description': '''Large-scale property approximately 18 miles north of Interstate-12 near Covington.
Features an on-site 500 kV-class Entergy transmission line and a 350 MW utility-scale solar project
that has advanced through the MISO Generator Interconnection Queue.''',
        'key_features': [
            '1,503 contiguous acres',
            '500 kV transmission line ON-SITE',
            '350 MW solar project in MISO queue',
            'Entergy Louisiana service territory',
            '18 miles north of I-12',
        ],
        'contact_email': 'mpalmisano1991@gmail.com',
    }
    manager.setup_property(property_data)
    console.print("✓ Property configured")

    console.print("\n[bold green]Initialization complete![/bold green]")
    console.print("\nNext steps:")
    console.print("  1. Configure email credentials: [cyan]cp .env.example .env[/cyan] and edit")
    console.print("  2. View prospects: [cyan]python cli.py prospects list[/cyan]")
    console.print("  3. Preview templates: [cyan]python cli.py templates show[/cyan]")
    console.print("  4. Start outreach: [cyan]python cli.py outreach start[/cyan]")


@cli.group()
def prospects():
    """Manage prospect companies and contacts"""
    pass


@prospects.command('list')
@click.option('--category', '-c', help='Filter by category')
@click.option('--limit', '-l', default=20, help='Number of results')
def list_prospects(category, limit):
    """List prospect companies"""
    manager = get_outreach_manager()
    companies = manager.get_companies_by_category(category)[:limit]

    table = Table(title="Prospect Companies")
    table.add_column("Name", style="cyan")
    table.add_column("Category", style="magenta")
    table.add_column("Priority", justify="right")
    table.add_column("HQ")
    table.add_column("Contacts", justify="right")

    for c in companies:
        table.add_row(
            c['name'][:40],
            c['category'],
            str(c['priority_score']),
            c['headquarters'] or '',
            str(c['contacts_count'])
        )

    console.print(table)
    console.print(f"\nTotal: {len(companies)} companies")


@prospects.command('categories')
def list_categories():
    """List prospect categories"""
    categories = [
        ('hyperscaler', 'AWS, Google, Microsoft, Meta, etc.'),
        ('colocation', 'Equinix, Digital Realty, QTS, etc.'),
        ('dc_developer', 'Vantage, EdgeCore, Stack, etc.'),
        ('private_equity', 'Blackstone, KKR, DigitalBridge, etc.'),
        ('telecom', 'Lumen, Zayo, Crown Castle, etc.'),
        ('dc_broker', 'JLL, CBRE, Cushman & Wakefield, etc.'),
    ]

    table = Table(title="Prospect Categories")
    table.add_column("Category", style="cyan")
    table.add_column("Examples")

    for cat, examples in categories:
        table.add_row(cat, examples)

    console.print(table)


@prospects.command('show')
@click.argument('company_name')
def show_prospect(company_name):
    """Show details for a specific company"""
    session = get_session()
    company = session.query(Company).filter(
        Company.name.ilike(f'%{company_name}%')
    ).first()

    if not company:
        console.print(f"[red]Company not found: {company_name}[/red]")
        return

    console.print(Panel(f"""
[bold cyan]{company.name}[/bold cyan]

[bold]Category:[/bold] {company.category}
[bold]Website:[/bold] {company.website or 'N/A'}
[bold]Headquarters:[/bold] {company.headquarters or 'N/A'}
[bold]Priority Score:[/bold] {company.priority_score}

[bold]Description:[/bold]
{company.description or 'N/A'}

[bold]DC Footprint:[/bold]
{company.dc_footprint or 'N/A'}

[bold]Expansion News:[/bold]
{company.expansion_news or 'N/A'}

[bold]Contacts:[/bold] {len(company.contacts)}
""", title="Company Details"))


@cli.group()
def templates():
    """Manage email and post templates"""
    pass


@templates.command('list')
def list_templates():
    """List available templates"""
    table = Table(title="Email Templates")
    table.add_column("Name", style="cyan")
    table.add_column("Type")
    table.add_column("Subject/Title")

    for t in ALL_TEMPLATES:
        table.add_row(
            t['name'],
            'Follow-up' if t.get('is_follow_up') else 'Initial',
            t.get('subject', '')[:50] + '...' if len(t.get('subject', '')) > 50 else t.get('subject', '')
        )

    console.print(table)

    console.print("\n[bold]Reddit Templates:[/bold]")
    for t in ALL_REDDIT_TEMPLATES:
        console.print(f"  • r/{t['subreddit']}: {t['title'][:60]}...")


@templates.command('show')
@click.argument('template_name', default='Initial Outreach - Professional')
def show_template(template_name):
    """Show a specific template"""
    for t in ALL_TEMPLATES:
        if template_name.lower() in t['name'].lower():
            console.print(Panel(f"""
[bold]Subject:[/bold]
{t.get('subject', 'N/A')}

[bold]Body:[/bold]
{t['body']}
""", title=t['name']))
            return

    console.print(f"[red]Template not found: {template_name}[/red]")


@templates.command('reddit')
@click.argument('subreddit', default='datacenter')
def show_reddit_template(subreddit):
    """Show Reddit post template for a subreddit"""
    for t in ALL_REDDIT_TEMPLATES:
        if t['subreddit'] == subreddit:
            console.print(Panel(f"""
[bold]Subreddit:[/bold] r/{t['subreddit']}

[bold]Title:[/bold]
{t['title']}

[bold]Body:[/bold]
{t['body']}
""", title=f"Reddit Template: r/{subreddit}"))
            return

    console.print(f"[red]No template for r/{subreddit}[/red]")


@templates.command('linkedin')
def show_linkedin_template():
    """Show LinkedIn post template"""
    console.print(Panel(f"""
[bold]LinkedIn Post:[/bold]

{LINKEDIN_ANNOUNCEMENT['content']}
""", title="LinkedIn Announcement Template"))


@templates.command('press-release')
def show_press_release():
    """Show press release template"""
    console.print(Panel(f"""
{PRESS_RELEASE['body']}
""", title="Press Release Template"))


@cli.group()
def outreach():
    """Manage outreach campaigns"""
    pass


@outreach.command('status')
def outreach_status():
    """Show current outreach status"""
    manager = get_outreach_manager()
    stats = manager.get_stats()

    console.print(Panel(f"""
[bold cyan]Outreach Statistics[/bold cyan]

[bold]Prospects:[/bold]
  Companies:  {stats['companies']}
  Contacts:   {stats['contacts']}
  Contacted:  {stats['contacted']}
  Responded:  {stats['responded']}
  Interested: {stats['interested']}

[bold]Outreach:[/bold]
  Emails Sent:   {stats['emails_sent']}
  Forum Posts:   {stats['forum_posts']}
  Response Rate: {stats['response_rate']}

Last Updated: {stats['last_updated']}
""", title="Outreach Status"))


@outreach.command('email')
@click.option('--to', '-t', required=True, help='Recipient email')
@click.option('--template', '-T', default='Initial Outreach - Professional', help='Template name')
@click.option('--company', '-c', default='', help='Company name for personalization')
@click.pass_context
def send_email(ctx, to, template, company):
    """Send a single outreach email"""
    dry_run = ctx.obj['dry_run']
    manager = get_outreach_manager(dry_run=dry_run)

    # Find template
    selected_template = None
    for t in ALL_TEMPLATES:
        if template.lower() in t['name'].lower():
            selected_template = t
            break

    if not selected_template:
        console.print(f"[red]Template not found: {template}[/red]")
        return

    # Send email
    result = manager.email_service.send_outreach_email(
        contact_name='',
        contact_email=to,
        company_name=company,
        template=selected_template,
        property_data={
            'acreage': '1,503',
            'location': 'St. Tammany Parish, Louisiana',
            'power_description': '500 kV on-site transmission'
        }
    )

    if result['success']:
        console.print(f"[green]✓ Email sent to {to}[/green]")
        if dry_run:
            console.print("[yellow](Dry run - email not actually sent)[/yellow]")
    else:
        console.print(f"[red]✗ Failed to send: {result.get('error', 'Unknown error')}[/red]")


@outreach.command('campaign')
@click.option('--category', '-c', default='hyperscaler', help='Target category')
@click.option('--limit', '-l', default=10, help='Max emails to send')
@click.pass_context
def run_campaign(ctx, category, limit):
    """Run an email campaign to prospects"""
    dry_run = ctx.obj['dry_run']

    console.print(f"[bold]Running campaign for category: {category}[/bold]")
    if dry_run:
        console.print("[yellow]Dry run mode - no emails will be sent[/yellow]")

    manager = get_outreach_manager(dry_run=dry_run)

    # Get contacts in category
    session = get_session()
    companies = session.query(Company).filter(Company.category == category).all()

    contacts = []
    for company in companies:
        for contact in company.contacts:
            if contact.email:
                contacts.append({
                    'name': contact.full_name,
                    'email': contact.email,
                    'company': company.name
                })

    contacts = contacts[:limit]

    if not contacts:
        console.print("[yellow]No contacts found for this category[/yellow]")
        return

    console.print(f"Found {len(contacts)} contacts")

    # Get appropriate template
    from src.templates import get_template_for_category
    template = get_template_for_category(category)

    # Send emails
    with console.status("[bold green]Sending emails..."):
        for i, contact in enumerate(contacts, 1):
            result = manager.email_service.send_outreach_email(
                contact_name=contact['name'],
                contact_email=contact['email'],
                company_name=contact['company'],
                template=template,
                property_data={
                    'acreage': '1,503',
                    'location': 'St. Tammany Parish, Louisiana',
                    'power_description': '500 kV on-site transmission'
                }
            )

            status = "✓" if result['success'] else "✗"
            console.print(f"  {i}/{len(contacts)} {status} {contact['email']}")

    console.print(f"\n[bold green]Campaign complete![/bold green]")


@cli.group()
def forums():
    """Manage forum and social posts"""
    pass


@forums.command('guide')
def posting_guide():
    """Show guide for forum posting"""
    service = get_forum_service()
    console.print(Markdown(service.get_posting_guide()))


@forums.command('platforms')
def list_platforms():
    """List recommended platforms for posting"""
    service = get_forum_service()

    table = Table(title="Recommended Platforms")
    table.add_column("Platform", style="cyan")
    table.add_column("Type")
    table.add_column("Method")
    table.add_column("Notes")

    for forum in service.forums:
        table.add_row(
            forum['name'],
            forum['type'],
            forum['posting_method'],
            forum.get('notes', '')[:40] + '...' if len(forum.get('notes', '')) > 40 else forum.get('notes', '')
        )

    console.print(table)


@forums.command('subreddits')
def list_subreddits():
    """List relevant subreddits"""
    from src.services.forum_service import get_reddit_service
    service = get_reddit_service()
    subreddits = service.get_relevant_subreddits()

    table = Table(title="Relevant Subreddits")
    table.add_column("Subreddit", style="cyan")
    table.add_column("Subscribers")
    table.add_column("Post Type")

    for sub in subreddits:
        table.add_row(
            f"r/{sub['name']}",
            sub['subscribers'],
            sub['post_type']
        )

    console.print(table)


@forums.command('linkedin-targets')
def linkedin_targets():
    """Show LinkedIn search queries for finding prospects"""
    service = get_linkedin_service()
    searches = service.get_target_searches()

    console.print("[bold]LinkedIn Search Queries for Finding Prospects:[/bold]\n")
    for i, query in enumerate(searches, 1):
        console.print(f"  {i}. {query}")

    console.print("\n[dim]Use these in LinkedIn's search bar or Sales Navigator[/dim]")


@cli.command()
def stats():
    """Show overall statistics"""
    manager = get_outreach_manager()
    stats = manager.get_stats()

    console.print(Panel(f"""
[bold cyan]📊 Datacenter Prospect Outreach Statistics[/bold cyan]

┌─────────────────────────────────────────┐
│  [bold]Prospect Database[/bold]                     │
├─────────────────────────────────────────┤
│  Companies:        {stats['companies']:>5}                │
│  Total Contacts:   {stats['contacts']:>5}                │
│  Contacted:        {stats['contacted']:>5}                │
│  Responded:        {stats['responded']:>5}                │
│  Interested:       {stats['interested']:>5}                │
├─────────────────────────────────────────┤
│  [bold]Outreach Activity[/bold]                     │
├─────────────────────────────────────────┤
│  Emails Sent:      {stats['emails_sent']:>5}                │
│  Forum Posts:      {stats['forum_posts']:>5}                │
│  Response Rate:    {stats['response_rate']:>5}                │
└─────────────────────────────────────────┘

Last Updated: {stats['last_updated']}
""", title="Dashboard"))


@cli.command()
@click.argument('email')
@click.option('--response', '-r', type=click.Choice(['interested', 'not_interested', 'more_info']), default='interested')
@click.option('--notes', '-n', default='')
def record_response(email, response, notes):
    """Record a response from a prospect"""
    manager = get_outreach_manager()
    manager.record_response(email, response, notes)
    console.print(f"[green]✓ Recorded {response} response from {email}[/green]")


@cli.command()
def dashboard():
    """Launch the web dashboard"""
    console.print("[bold]Starting web dashboard...[/bold]")
    console.print("Open http://localhost:5000 in your browser")
    console.print("Press Ctrl+C to stop\n")

    from dashboard.app import app
    app.run(host='0.0.0.0', port=5000, debug=True)


if __name__ == '__main__':
    cli()
