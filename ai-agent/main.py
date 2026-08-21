import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse



def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key == None:
        raise RuntimeError("No API key present")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="AI Agent")
    parser.add_argument("user_prompt", type=str, help="Please enter your prompt")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    messages = [
        {"role": "user", "content": args.user_prompt},
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )






    print("Hello from ai-agent!")



    if response.usage == None:
        raise RuntimeError("Error: check API key")
    else:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens }")

    print(response.choices[0].message.content)



if __name__ == "__main__":
    main()
