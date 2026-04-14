import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

from system_prompt import system_prompt
from available_functions import available_functions
from call_function import call_function

def verbose_response(args, response):
    print(f"User prompt: {args.user_prompt}")
    if response.usage_metadata is None:
        raise RuntimeError("Response does not contain usage metadata.")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
def generate_content(client,model_name, messages):
    response = client.models.generate_content(
        model= model_name,
        contents=messages,
        config = types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
    )
    return response

def main():
    load_dotenv()
    
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not found.")
    client = genai.Client(api_key=api_key)
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = generate_content(client, "gemini-2.5-flash", messages)

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if args.verbose:
            verbose_response(args, response)

        if not response.function_calls:
            print("Final response:")
            print(response.text)
            return

        function_results = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call)
             
            if function_call_result.parts is None:
                raise Exception("Function call result does not contain parts.")
            
            if function_call_result.parts[0].function_response is None:
                raise Exception("Function call result part does not contain function response.")  
            
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function call result part does not contain function response result.")  
            
            function_results.append(function_call_result.parts[0])

        if args.verbose:
            for result in function_results:
                print("->", result)

        messages.append(types.Content(role="user", parts=function_results))

    print("Max iterations reached without a final response.")
        
        



if __name__ == "__main__":
    main()

