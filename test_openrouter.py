#!/usr/bin/env python3
"""
Test OpenRouter/Mistral Integration
Verifies the chatbot is working with OpenRouter
"""

import requests
import json
import time
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv('backend/.env')

def test_openrouter_direct():
    """Test OpenRouter API directly"""
    print("🔧 Testing OpenRouter API Connection...")
    print("=" * 50)
    
    api_key = os.getenv('OPENROUTER_API_KEY')
    model = os.getenv('OPENROUTER_MODEL', 'mistralai/mistral-small-3.1-24b-instruct:free')
    
    if not api_key or api_key == 'your-openrouter-api-key-here':
        print("❌ OPENROUTER_API_KEY not configured!")
        print("\n📝 To fix this:")
        print("1. Get your API key from: https://openrouter.ai/keys")
        print("2. Update backend/.env file:")
        print("   OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here")
        print("3. Restart the backend server")
        return False
    
    print(f"✅ API Key found: {api_key[:20]}...")
    print(f"🤖 Model: {model}")
    
    try:
        from openai import OpenAI
        
        client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )
        
        print("\n📡 Making test request to OpenRouter...")
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say hello and confirm you're Mistral AI!"}
            ],
            max_tokens=100
        )
        
        print("✅ OpenRouter connection successful!")
        print(f"🤖 Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ OpenRouter connection failed: {e}")
        return False

def test_chatbot_integration():
    """Test the full chatbot integration"""
    print("\n\n🤖 Testing Chatbot Integration...")
    print("=" * 50)
    
    # Create test user
    signup_data = {'username': f'openrouter_test_{int(time.time())}', 'password': 'testpass123'}
    response = requests.post('http://localhost:8000/api/auth/signup', json=signup_data)
    
    if response.status_code == 200:
        token = response.json()['access_token']
        print('✅ Test user created')
    else:
        print('❌ Failed to create user - is the backend running?')
        print('   Run: cd backend && python start_server.py')
        return False
    
    headers = {'Authorization': f'Bearer {token}'}
    
    # Test AI chat
    print("\n📨 Sending test message...")
    test_message = "Hello! Can you help me create a task to learn about Mistral AI?"
    
    response = requests.post('http://localhost:8000/api/chat/', 
                           json={'message': test_message}, 
                           headers=headers,
                           timeout=30)
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Chatbot responded successfully!")
        print(f"🤖 Response: {result['response'][:150]}...")
        
        if result.get('tool_calls'):
            print(f"🔧 Tools used: {[t['tool'] for t in result['tool_calls']]}")
        
        return True
    else:
        print(f"❌ Chatbot error: {response.status_code}")
        print(f"   {response.text}")
        return False

def main():
    print("🎯 OpenRouter/Mistral Integration Test")
    print("=" * 50)
    
    # Test 1: Direct OpenRouter API
    openrouter_ok = test_openrouter_direct()
    
    if not openrouter_ok:
        print("\n⚠️ OpenRouter API test failed!")
        print("Please configure your OpenRouter API key first.")
        print("See OPENROUTER_SETUP.md for instructions.")
        return
    
    # Test 2: Full chatbot integration
    chatbot_ok = test_chatbot_integration()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 TEST SUMMARY")
    print("=" * 50)
    
    if openrouter_ok and chatbot_ok:
        print("🎉 ALL TESTS PASSED!")
        print("\n✅ Your chatbot is now powered by:")
        print("   • Provider: OpenRouter")
        print("   • Model: Mistral Small 3.1 (24B)")
        print("   • Cost: FREE")
        print("   • Features: Full AI capabilities")
        
        print("\n🚀 Ready to use!")
        print("   Frontend: http://localhost:3000/chat")
        print("   Backend: http://localhost:8000/api/chat/")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    main()