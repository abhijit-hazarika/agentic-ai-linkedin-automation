
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Read API key and model name
api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

# Validate API key
if not api_key:
    raise ValueError("Gemini API key is missing")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Define the prompt
prompt = """
Write a professional LinkedIn post about how
Agentic AI is transforming digital banking.

Keep it under 150 words and include
five relevant hashtags.
"""

# Generate AI response
response = client.models.generate_content(
    model=model_name,
    contents=prompt
)

# Display the generated content
print("\n--- Generated LinkedIn Post ---\n")
print(response.text)
