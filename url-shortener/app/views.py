from flask import Blueprint, request, jsonify, redirect
from app.utils import generate_short_code, is_valid_url
from app.models import store, clicks, timestamps
from datetime import datetime
from threading import Lock

bp = Blueprint('shortener', __name__)
lock = Lock()

@bp.route('/api/shorten', methods=['POST'])
def shorten():
    data = request.get_json()
    url = data.get('url')

    if not url or not is_valid_url(url):
        return jsonify({'error': 'Invalid URL'}), 400

    with lock:
        code = generate_short_code()
        while code in store:
            code = generate_short_code()
        store[code] = url
        clicks[code] = 0
        timestamps[code] = datetime.utcnow()

    return jsonify({
        'short_code': code,
        'short_url': f"http://localhost:5000/{code}"
    }), 201

@bp.route('/<short_code>', methods=['GET'])
def redirect_short_url(short_code):
    url = store.get(short_code)
    if not url:
        return jsonify({'error': 'Short URL not found'}), 404

    with lock:
        clicks[short_code] += 1

    return redirect(url, code=302)

@bp.route('/api/stats/<short_code>', methods=['GET'])
def stats(short_code):
    if short_code not in store:
        return jsonify({'error': 'Short URL not found'}), 404

    return jsonify({
        'url': store[short_code],
        'clicks': clicks[short_code],
        'created_at': timestamps[short_code].isoformat()
    }), 200
 
