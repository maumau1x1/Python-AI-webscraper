import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

template = "Say hello."
model = ChatGoogleGenerativeAI(model="gemini-flash-latest")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

response = chain.invoke({})
print(f"Type of response.content: {type(response.content)}")
print(f"Value of response.content: {response.content}")
