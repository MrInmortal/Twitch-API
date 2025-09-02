import os
import logging
from typing import Optional

# AI Service Integration
# Priority: OpenAI GPT-5 > Google Gemini > Fallback message

def get_openai_response(question: str) -> Optional[str]:
    """Get response from OpenAI GPT"""
    try:
        from openai import OpenAI
        
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            logging.warning("OpenAI API key not found")
            return None
            
        client = OpenAI(api_key=api_key)
        
        # System prompt for Twitch chat context
        system_prompt = """You are a helpful AI assistant for a Twitch chat. 
        Provide concise, friendly, and informative responses suitable for chat. 
        Keep responses under 400 characters when possible. 
        Be conversational and engaging. You can answer questions about any topic, 
        not just Twitch or streaming."""
        
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            max_tokens=150,  # Keep responses concise for chat
            temperature=0.7
        )
        
        content = response.choices[0].message.content
        return content.strip() if content else None
        
    except Exception as e:
        logging.error(f"OpenAI API error: {str(e)}")
        return None

def get_gemini_response(question: str) -> Optional[str]:
    """Get response from Google Gemini"""
    try:
        from google import genai
        
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            logging.warning("Gemini API key not found")
            return None
            
        client = genai.Client(api_key=api_key)
        
        # Format prompt for chat context
        prompt = f"""You are a helpful AI assistant for a Twitch chat. 
        Provide a concise, friendly, and informative response to this question suitable for chat.
        Keep your response under 400 characters when possible.
        Be conversational and engaging.
        
        Question: {question}"""
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # Fast model suitable for chat
            contents=prompt
        )
        
        if response.text:
            return response.text.strip()
        return None
        
    except Exception as e:
        logging.error(f"Gemini API error: {str(e)}")
        return None

def get_ai_response(question: str) -> str:
    """Get AI response with fallback logic"""
    
    # Validate input
    if not question or not question.strip():
        return "I didn't receive a question. Please ask me something!"
    
    question = question.strip()
    
    # Try OpenAI first
    response = get_openai_response(question)
    if response:
        return response
    
    # Try Gemini as fallback
    response = get_gemini_response(question)
    if response:
        return response
    
    # Final fallback message
    return ("I'm having trouble connecting to AI services right now. "
            "Please make sure the API keys are configured and try again later.")

def test_ai_services():
    """Test function to check which AI services are available"""
    results = {
        'openai': False,
        'gemini': False
    }
    
    test_question = "Hello, can you hear me?"
    
    # Test OpenAI
    if get_openai_response(test_question):
        results['openai'] = True
    
    # Test Gemini
    if get_gemini_response(test_question):
        results['gemini'] = True
    
    return results

if __name__ == "__main__":
    # Test the services
    print("Testing AI services...")
    services = test_ai_services()
    print(f"Available services: {services}")
    
    # Test a question
    test_response = get_ai_response("What is Python programming?")
    print(f"Test response: {test_response}")
