import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import call_function, available_functions


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise Exception("API key is not valid")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)

    for _ in range(20):
        result = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        candidates = result.candidates
        for candidate in candidates:
            messages.append(candidate.content)

        metadata = result.usage_metadata

        if args.verbose and metadata is not None:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {metadata.prompt_token_count}")
            print(f"Response tokens: {metadata.candidates_token_count}")

        functions = result.function_calls
        if functions is not None:
            function_call_results_list = []

            for fn in functions:
                function_call_result = call_function(fn, args.verbose)

                if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                    or not function_call_result.parts[0].function_response.response
                ):
                    raise RuntimeError(f"Empty function response for {fn.name}")

                function_call_results_list.append(function_call_result.parts[0])

                if args.verbose:
                    response_data = function_call_result.parts[
                        0
                    ].function_response.response
                    result_text = response_data.get("result", "")
                    print(f"-> {result_text}")

            messages.append(
                types.Content(role="user", parts=function_call_results_list)
            )
        else:
            print(result.text)
            return

    sys.exit(1)


if __name__ == "__main__":
    main()
