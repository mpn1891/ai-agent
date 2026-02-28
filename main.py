import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from functions.call_function import available_functions, call_function
import sys

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=api_key)

def main():
    
    
    parser = argparse.ArgumentParser(description="Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    
    for _ in range(20):
        response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages,config=types.GenerateContentConfig( tools=[available_functions], system_instruction=system_prompt))
        p_tokens = response.usage_metadata.prompt_token_count
        r_tokens = response.usage_metadata.candidates_token_count
        
        history = response.candidates
        for msg in history:
            messages.append(msg.content)
                
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {p_tokens}")
            print(f"Response tokens: {r_tokens}")
            
        f_list = response.function_calls
        f_responses = []
        
        if f_list == None:
            print(response.text)
            return
        else:
            for f_call in f_list:
                f_call_result = call_function(f_call, args.verbose)
                if not f_call_result.parts:
                    raise Exception("Emprty Parts")
                if f_call_result.parts[0].function_response == None:
                    raise Exception("f response is none")
                if f_call_result.parts[0].function_response.response == None:
                    raise Exception("f response.response is none")
                f_responses.append(f_call_result.parts[0])
                if args.verbose:
                    print(f"-> {f_call_result.parts[0].function_response.response}")
                    
        messages.append(types.Content(role="user", parts=f_responses))
        
    print(f"Max number of loops reached")
        
    exit(1)
                        

if __name__ == "__main__":
    main()
