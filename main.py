import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import sys

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY") #When the program starts, load the environment variables from the .env file
                                            #using the dotenv library, and read the API key
                                            
    if api_key is None:
        raise Exception("API Key doesn't exist")
    client = genai.Client(api_key=api_key) #use the API key to create a new instance of a Gemini client:

    parser = argparse.ArgumentParser(description="AI-agent") #updated code to accept the prompt as a command-line argument.
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output") #added an optional command-line flag, --verbose
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])] #the model can see the entire conversation and respond within the larger context of the conversation.

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            )
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if not response.usage_metadata:
            raise Exception("No Metadata available")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}") #the number of tokens in the prompt that was sent to the model
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}") #the number of tokens in the model's response

        if not response.function_calls:
            print(response.text)
            break
        else:
            function_responses = []
            for function in response.function_calls:
                function_call_result = call_function(function, args.verbose)

                if function_call_result.parts == []:
                    raise Exception
                if function_call_result.parts[0].function_response == None:
                    raise Exception
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception
                
                function_responses.append(function_call_result.parts[0])
                
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_responses))
    else:
        print("The model could not produce the final answer")
        sys.exit(1)
if __name__ == "__main__":
    main()
