import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function


def main():
    #api key stuff
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError ("you don't have an api key.")
    client = genai.Client(api_key=api_key)

    #parser stuff
    parser = argparse.ArgumentParser(description="Chatbot, it talks to you like a person!")
    parser.add_argument("user_prompt", type=str, help="You need to give it a prompt, that's how this works.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    #calls the agent
    i = 1
    for _ in range(20):
        i += 1
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
        )
        if response.candidates != []:
            for candidate in response.candidates:
                messages.append(candidate.content)

        #prompt token shenanigans
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count

        if prompt_tokens == None or response_tokens == None:
            raise RuntimeError ("failed api request, please try again.")

        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}\nPrompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}")
    
        #calling function time
        function_results = []
        if response.function_calls == None:
            print(response.text)
            break
        else:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)
                if function_call_result.parts == []:
                    raise Exception ("parts is empty, something with the function call failed")
                if function_call_result.parts[0].function_response == None:
                    raise Exception ("function response is empty, something with the function call failed")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception ("function response's response is empty, something with the function call failed")
                function_results.append(function_call_result.parts[0])
                if args.verbose == True:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                messages.append(types.Content(role="user", parts=function_results))
    
        if args.verbose == False:
            print(function_results)
        if i == 20:
            print("the agent took too long to solve your problem D:")
            sys.exit(1)

    

            

if __name__ == "__main__":
    main()
