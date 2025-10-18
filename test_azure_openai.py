#!/usr/bin/env python3
"""
Test script for Azure OpenAI integration
This script tests the connection to Azure OpenAI using the same configuration
that the main dataextract_medsafety.py script will use.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from openai import AzureOpenAI

def test_azure_openai():
    """Test Azure OpenAI connection and basic chat completion."""
    
    # Load environment variables
    load_dotenv()
    
    # Get Azure OpenAI configuration
    azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    azure_api_version = os.getenv("AZURE_OPENAI_API_VERSION")
    azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    
    # Validate configuration
    if not all([azure_endpoint, azure_api_version, azure_deployment, api_key]):
        print("❌ Missing Azure OpenAI configuration in .env file")
        print("Required variables:")
        print("  AZURE_OPENAI_API_KEY")
        print("  AZURE_OPENAI_ENDPOINT")
        print("  AZURE_OPENAI_DEPLOYMENT")
        print("  AZURE_OPENAI_API_VERSION")
        return False
    
    if api_key == "<your-api-key>":
        print("❌ Please replace <your-api-key> with your actual Azure OpenAI API key in .env")
        return False
    
    print("🔧 Azure OpenAI Configuration:")
    print(f"  Endpoint: {azure_endpoint}")
    print(f"  Deployment: {azure_deployment}")
    print(f"  API Version: {azure_api_version}")
    print(f"  API Key: {api_key[:10]}...{api_key[-5:] if len(api_key) > 15 else '***'}")
    
    try:
        # Initialize Azure OpenAI client
        print("\n🚀 Initializing Azure OpenAI client...")
        client = AzureOpenAI(
            api_key=api_key,
            azure_endpoint=azure_endpoint,
            api_version=azure_api_version
        )
        
        # Test basic chat completion
        print("💬 Testing chat completion...")
        response = client.chat.completions.create(
            model=azure_deployment,  # Use deployment name for Azure
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say 'Hello, Azure OpenAI!' and confirm you're working correctly."}
            ],
            max_tokens=100,
            temperature=0
        )
        
        result = response.choices[0].message.content
        print(f"✅ Success! Response: {result}")
        return True
        
    except Exception as e:
        print(f"❌ Error testing Azure OpenAI: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Azure OpenAI Integration")
    print("=" * 50)
    
    success = test_azure_openai()
    
    if success:
        print("\n🎉 Azure OpenAI integration is working correctly!")
        print("You can now run the main script with:")
        print("  python scripts/dataextract_medsafety.py --rows 1")
    else:
        print("\n💡 Please check your .env configuration and try again.")