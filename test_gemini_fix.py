import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

try:
    model = ChatGoogleGenerativeAI(model="gemini-flash-latest")
    print("Successfully initialized ChatGoogleGenerativeAI")
    
    # Try a simple generation to ensure model access
    response = model.invoke("Hello, are you working?")
    print(f"Model response: {response.content}")
    
except Exception as e:
    print(f"Failed: {e}")
