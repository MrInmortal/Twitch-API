# Nightbot AI API

## Overview

This is a Flask-based web API designed to provide AI-powered responses for Twitch chat integration via Nightbot. The service implements a fallback system that prioritizes OpenAI GPT-5, then Google Gemini, with appropriate error handling. It includes rate limiting to prevent abuse and features a simple web interface for testing the API functionality.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Framework
- **Flask-based REST API** with a single main endpoint `/api/ask` that accepts both GET and POST requests
- **Modular AI service layer** (`ai_service.py`) that abstracts AI provider logic from the main application
- **In-memory rate limiting** using Python dictionaries to track request timestamps per identifier
- **Environment-based configuration** for API keys and session secrets

### AI Integration Strategy
- **Hierarchical fallback system**: OpenAI GPT-5 → Google Gemini → Default fallback message
- **Twitch-optimized responses**: System prompts configured for chat context with 400-character limits
- **Error handling**: Graceful degradation when AI services are unavailable
- **Response optimization**: Max tokens set to 150 for concise chat responses

### Frontend Architecture
- **Bootstrap-based responsive UI** with dark theme for testing
- **Vanilla JavaScript** for form handling and API communication
- **Real-time feedback**: Loading states, error handling, and response display
- **Example questions**: Pre-built questions for easy testing

### Request Handling
- **Multi-format support**: JSON and form-data request parsing
- **Rate limiting**: 10 requests per minute per identifier to prevent spam
- **Proxy-aware**: ProxyFix middleware for proper request handling behind reverse proxies

## External Dependencies

### AI Services
- **OpenAI API**: Primary AI provider using GPT-5 model with chat completions endpoint
- **Google Gemini**: Secondary AI provider as fallback option
- **Authentication**: Environment variables for `OPENAI_API_KEY` and `GEMINI_API_KEY`

### Frontend Libraries
- **Bootstrap 5**: CSS framework with dark theme variant
- **Font Awesome 6.4.0**: Icon library for UI elements
- **CDN delivery**: External hosting for CSS and icon resources

### Python Dependencies
- **Flask**: Web framework for API endpoints and static file serving
- **Werkzeug**: WSGI utilities including ProxyFix middleware
- **OpenAI Python SDK**: Official client library for OpenAI API integration
- **Google GenAI**: Python client for Google Gemini API access

### Infrastructure Requirements
- **Environment variables**: Required for API keys and session management
- **Static file serving**: Flask handles CSS, JavaScript, and template rendering
- **WSGI compatibility**: Ready for deployment on various hosting platforms