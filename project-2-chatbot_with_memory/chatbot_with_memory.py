from openai import OpenAI
from dotenv import load_dotenv
import os
from prompts import ai_motivational_speaker

# Step 1: load environment variables from .env
load_dotenv()


# Step 2: Get API key and define parameters
api_key = os.getenv("GEMINI_API_KEY")
model = "gemini-2.5-flash-lite"
base_url="https://generativelanguage.googleapis.com/v1beta/openai/"

# Step 3: Initialize client
client = OpenAI(base_url=base_url, api_key=api_key)

#system prompt

ai_motivational_speaker=ai_motivational_speaker


# Step 5: Define the function to get response
def get_response(message, history):
    messages = [{"role": "system", "content": ai_motivational_speaker}]
    messages.extend(history)
    messages.append({"role": "user", "content": message})
    
    response = client.chat.completions.create(
        model=model,
        messages=messages
    )
    ai_response = response.choices[0].message.content
    return ai_response


