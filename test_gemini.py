"""
Test script to verify Gemini API configuration
Run this to check if your GOOGLE_API_KEY is working
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

def test_gemini_connection():
    """Test Gemini API connection"""
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        print("❌ ERROR: GOOGLE_API_KEY not found in environment")
        print("   Please create a .env file with:")
        print("   GOOGLE_API_KEY=your_key_here")
        return False
    
    print(f"✓ Found GOOGLE_API_KEY (length: {len(api_key)})")
    
    model_name = os.getenv("GEMINI_MODEL", "gemini-pro")
    print(f"✓ Using model: {model_name}")
    
    try:
        print("\n🔌 Testing Gemini API connection...")
        llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0.7,
            google_api_key=api_key
        )
        
        # Test with a simple prompt
        print("📝 Sending test prompt...")
        response = llm.invoke("Say 'Hello, Helios-Watch!' in one sentence.")
        
        print(f"\n✅ SUCCESS! Gemini API is working!")
        print(f"📤 Response: {response.content}")
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: Failed to connect to Gemini API")
        print(f"   Error: {str(e)}")
        print("\n💡 Troubleshooting:")
        print("   1. Check if your GOOGLE_API_KEY is correct")
        print("   2. Get a new key from: https://makersuite.google.com/app/apikey")
        print("   3. Make sure the key has proper permissions")
        print("   4. Check your internet connection")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Gemini API Connection Test")
    print("=" * 50)
    print()
    
    success = test_gemini_connection()
    
    print()
    print("=" * 50)
    if success:
        print("✅ Your Gemini API is configured correctly!")
        print("   You can now run the main application.")
    else:
        print("❌ Please fix the issues above before running the app.")
    print("=" * 50)

