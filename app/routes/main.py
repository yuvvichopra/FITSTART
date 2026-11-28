import os
from flask import Blueprint, render_template, send_from_directory, current_app
from app.services.research_data import get_all_sources

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('main/index.html')

@main_bp.route('/research')
def research():
    sources = get_all_sources()
    return render_template('main/research.html', sources=sources)

@main_bp.route('/about')
def about():
    return render_template('main/about.html')

@main_bp.route('/google0ef7eca96087771c.html')
def google_verification():
    return send_from_directory(
        os.path.join(current_app.root_path, 'static'),
        'google0ef7eca96087771c.html',
        mimetype='text/html'
    )
