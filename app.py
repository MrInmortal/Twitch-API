import os
import logging
from datetime import datetime, timedelta
from collections import defaultdict
from flask import Flask, request, jsonify, render_template
from werkzeug.middleware.proxy_fix import ProxyFix
from ai_service import get_ai_response

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Simple in-memory rate limiting
rate_limit_storage = defaultdict(list)
RATE_LIMIT_REQUESTS = 10  # requests per minute
RATE_LIMIT_WINDOW = 60  # seconds

def is_rate_limited(identifier):
    """Simple rate limiting check"""
    now = datetime.now()
    # Clean old requests
    rate_limit_storage[identifier] = [
        timestamp for timestamp in rate_limit_storage[identifier] 
        if (now - timestamp).seconds < RATE_LIMIT_WINDOW
    ]
    
    # Check if limit exceeded
    if len(rate_limit_storage[identifier]) >= RATE_LIMIT_REQUESTS:
        return True
    
    # Add current request
    rate_limit_storage[identifier].append(now)
    return False

@app.route('/')
def index():
    """Simple testing interface"""
    return render_template('index.html')

@app.route('/api/ask', methods=['POST', 'GET'])
def ask_question():
    """Main API endpoint for Nightbot questions"""
    try:
        # Get question from request
        if request.method == 'POST':
            if request.is_json:
                data = request.get_json()
                question = data.get('question', '').strip()
            else:
                question = request.form.get('question', '').strip()
        else:  # GET request (for Nightbot compatibility)
            question = request.args.get('question', '').strip()
        
        if not question:
            return jsonify({
                'error': 'No question provided',
                'message': 'Please provide a question parameter'
            }), 400
        
        # Rate limiting (use IP as identifier)
        client_ip = request.remote_addr
        if is_rate_limited(client_ip):
            return jsonify({
                'error': 'Rate limit exceeded',
                'message': 'Too many requests. Please wait a moment.'
            }), 429
        
        # Log the incoming question
        app.logger.info(f"Question received from {client_ip}: {question}")
        
        # Get AI response
        response = get_ai_response(question)
        
        # Format response for Nightbot (simple text response)
        result = {
            'response': response,
            'timestamp': datetime.now().isoformat(),
            'status': 'success'
        }
        
        app.logger.info(f"Response sent: {response[:100]}...")
        return jsonify(result)
        
    except Exception as e:
        app.logger.error(f"Error processing question: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': 'Sorry, I encountered an error while processing your question. Please try again.',
            'status': 'error'
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'Nightbot AI API'
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Endpoint not found',
        'message': 'The requested endpoint does not exist'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
