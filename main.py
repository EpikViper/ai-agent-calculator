import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import SYSTEM_PROMPT
from call_function import available_functions, call_function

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

for _ in range(20):
    generated_content = client.models.generate_content(model='gemini-2.5-flash', contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=SYSTEM_PROMPT))

    if len(generated_content.candidates) > 0:
        for candidate in generated_content.candidates:
            messages.append(candidate.content)

    metadata = generated_content.usage_metadata

    if metadata is None: raise RuntimeError()

    function_calls = generated_content.function_calls

    if function_calls is not None:
        function_results = []
        for function_call in function_calls:
            function_call_result = call_function(function_call)
            
            parts = function_call_result.parts
            if parts is None:
                raise Exception()

            func_response = parts[0].function_response
            
            if func_response is None:
                raise Exception()

            response = func_response.response

            if response is None:
                raise Exception()

            function_results.append(parts[0])
            
            if args.verbose is True:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_results))
    else:
        print(generated_content.text)
        break
else:
    exit(1)