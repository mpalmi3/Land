"""
Web Dashboard for Datacenter Prospect Outreach System
"""
from flask import Flask, render_template, jsonify, request, redirect, url_for
from flask_cors import CORS
import sys
import os

# Add parent to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.models import get_session, Company, Contact, Campaign, OutreachLog, ForumPost, Analytics
from src.services.outreach_manager import get_outreach_manager
from src.templates import ALL_TEMPLATES, ALL_REDDIT_TEMPLATES, LINKEDIN_ANNOUNCEMENT

app = Flask(__name__)
CORS(app)


@app.route('/')
def index():
    """Dashboard home page"""
    manager = get_outreach_manager()
    stats = manager.get_stats()
    return render_template('index.html', stats=stats)


@app.route('/api/stats')
def api_stats():
    """Get statistics as JSON"""
    manager = get_outreach_manager()
    return jsonify(manager.get_stats())


@app.route('/api/companies')
def api_companies():
    """Get companies list"""
    category = request.args.get('category')
    manager = get_outreach_manager()
    companies = manager.get_companies_by_category(category)
    return jsonify(companies)


@app.route('/api/companies/<int:company_id>')
def api_company_detail(company_id):
    """Get company details"""
    session = get_session()
    company = session.query(Company).get(company_id)
    if not company:
        return jsonify({'error': 'Not found'}), 404

    return jsonify({
        'id': company.id,
        'name': company.name,
        'category': company.category,
        'website': company.website,
        'linkedin_url': company.linkedin_url,
        'description': company.description,
        'headquarters': company.headquarters,
        'dc_footprint': company.dc_footprint,
        'expansion_news': company.expansion_news,
        'priority_score': company.priority_score,
        'contacts': [{
            'id': c.id,
            'name': c.full_name,
            'title': c.title,
            'email': c.email,
            'status': c.status
        } for c in company.contacts]
    })


@app.route('/api/contacts')
def api_contacts():
    """Get contacts list"""
    status = request.args.get('status')
    session = get_session()

    query = session.query(Contact).join(Company)
    if status:
        query = query.filter(Contact.status == status)

    contacts = query.order_by(Company.priority_score.desc()).limit(100).all()

    return jsonify([{
        'id': c.id,
        'name': c.full_name,
        'email': c.email,
        'title': c.title,
        'company': c.company.name if c.company else None,
        'status': c.status
    } for c in contacts])


@app.route('/api/outreach-log')
def api_outreach_log():
    """Get outreach history"""
    session = get_session()
    logs = session.query(OutreachLog).order_by(
        OutreachLog.created_at.desc()
    ).limit(50).all()

    return jsonify([{
        'id': l.id,
        'contact_email': l.contact.email if l.contact else None,
        'contact_name': l.contact.full_name if l.contact else None,
        'company': l.contact.company.name if l.contact and l.contact.company else None,
        'channel': l.channel,
        'status': l.status,
        'subject': l.subject,
        'sent_at': l.sent_at.isoformat() if l.sent_at else None,
        'replied_at': l.replied_at.isoformat() if l.replied_at else None
    } for l in logs])


@app.route('/api/templates')
def api_templates():
    """Get available templates"""
    templates = []
    for t in ALL_TEMPLATES:
        templates.append({
            'name': t['name'],
            'type': 'email',
            'is_follow_up': t.get('is_follow_up', False),
            'subject': t.get('subject', ''),
            'body_preview': t['body'][:200] + '...'
        })

    for t in ALL_REDDIT_TEMPLATES:
        templates.append({
            'name': f"Reddit: r/{t['subreddit']}",
            'type': 'reddit',
            'is_follow_up': False,
            'subject': t['title'],
            'body_preview': t['body'][:200] + '...'
        })

    return jsonify(templates)


@app.route('/api/template/<name>')
def api_template_detail(name):
    """Get template details"""
    for t in ALL_TEMPLATES:
        if t['name'] == name:
            return jsonify({
                'name': t['name'],
                'type': 'email',
                'subject': t.get('subject', ''),
                'body': t['body']
            })

    for t in ALL_REDDIT_TEMPLATES:
        if f"r/{t['subreddit']}" in name:
            return jsonify({
                'name': name,
                'type': 'reddit',
                'subreddit': t['subreddit'],
                'title': t['title'],
                'body': t['body']
            })

    return jsonify({'error': 'Not found'}), 404


@app.route('/api/record-response', methods=['POST'])
def api_record_response():
    """Record a prospect response"""
    data = request.json
    email = data.get('email')
    response_type = data.get('response_type')
    notes = data.get('notes', '')

    if not email or not response_type:
        return jsonify({'error': 'Missing required fields'}), 400

    manager = get_outreach_manager()
    manager.record_response(email, response_type, notes)

    return jsonify({'success': True, 'message': f'Response recorded for {email}'})


@app.route('/api/send-email', methods=['POST'])
def api_send_email():
    """Send a single outreach email"""
    data = request.json
    to_email = data.get('to')
    template_name = data.get('template', 'Initial Outreach - Professional')
    company = data.get('company', '')
    dry_run = data.get('dry_run', True)

    # Find template
    template = None
    for t in ALL_TEMPLATES:
        if t['name'] == template_name:
            template = t
            break

    if not template:
        return jsonify({'error': 'Template not found'}), 400

    manager = get_outreach_manager(dry_run=dry_run)
    result = manager.email_service.send_outreach_email(
        contact_name='',
        contact_email=to_email,
        company_name=company,
        template=template,
        property_data={
            'acreage': '1,503',
            'location': 'St. Tammany Parish, Louisiana',
            'power_description': '500 kV on-site transmission'
        }
    )

    return jsonify(result)


@app.route('/api/analytics')
def api_analytics():
    """Get analytics data"""
    session = get_session()
    analytics = session.query(Analytics).order_by(Analytics.date.desc()).limit(30).all()

    return jsonify([{
        'date': a.date.isoformat() if a.date else None,
        'emails_sent': a.emails_sent,
        'emails_opened': a.emails_opened,
        'emails_replied': a.emails_replied,
        'forum_posts': a.forum_posts,
        'prospects_responded': a.prospects_responded,
        'prospects_interested': a.prospects_interested
    } for a in analytics])


# Error handlers
@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
