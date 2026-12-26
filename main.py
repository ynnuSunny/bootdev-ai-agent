import argparse
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from call_function import available_functions, call_function
from prompts import system_prompt

MODEL = "nvidia/nemotron-3.5-lightning:free"


def main():
    parser = argparse.ArgumentParser(description="Calculator coding assistant")
    parser.add_argument("user_prompt")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    load_dotenv(Path(__file__).with_name(".env"))
    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("Set OPENROUTER_API_KEY in .env")
    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=key,
                    timeout=45, max_retries=1)
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
    for turn in range(20):
        response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=available_functions,
            temperature=0, max_tokens=2600,
            extra_body={"reasoning": {"enabled": False}},
        )
        if not response.usage:
            raise RuntimeError("Missing usage metadata")
        if args.verbose:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        message = response.choices[0].message
        messages.append(message)
        if not message.tool_calls:
            print("Final response:")
            print(message.content)
            return
        for call in message.tool_calls:
            result = call_function(call, args.verbose)
            if not result["content"]:
                raise RuntimeError("Empty tool output")
            if args.verbose:
                print(f"-> {result['content']}")
            messages.append(result)
    raise SystemExit("Stopped after 20 turns without a final answer.")


if __name__ == "__main__":
    main()
