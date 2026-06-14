import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None: raise RuntimeError()

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]

generated_content = client.models.generate_content(model='gemini-3.1-flash-lite', contents=messages)

metadata = generated_content.usage_metadata

if metadata is None: raise RuntimeError()

if args.verbose is True:
    print(f"User prompt: {generated_content.text}")
    print(f'Prompt tokens: {metadata.prompt_token_count}')
    print(f'Response tokens: {metadata.candidates_token_count}')  
else:
    print(generated_content.text)
