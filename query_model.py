import argparse
from pathlib import Path

import litellm
from dotenv import load_dotenv

litellm.drop_params = True


def get_cli() -> argparse.ArgumentParser:
    """Set up and return the command line argument parser."""
    parser = argparse.ArgumentParser(description="Prompt LLMs")
    parser.add_argument("--temperature", type=float, default=1., help="Temperature for LLM decoding.")
    parser.add_argument("--model", type=str, required=True, help="Model name for litellm")

    return parser

def format_prompt(prompt: str) -> list[dict[str, str]]:
    return [{"role": "user", "content": prompt}]


def query_model(
        prompt: list[dict[str, str]], model: str, args: argparse.ArgumentParser
) -> tuple[str, float]:
    """Query the language model."""
    response = litellm.completion(model=model, messages=prompt, temperature=args.temperature)

    content = response.choices[0].message.content
    # TODO: potentially show cost.
    # cost = litellm.completion_cost(completion_response=response) 

    return content


def main():
    env_file = Path(".env")
    if env_file.exists():
        load_dotenv()
    else:
        print("Warning: No .env file found. Please set all language model API keys as environment variables.")
        print("For example: export OPENAI_API_KEY=your_key_here")

    parser = get_cli()
    args = parser.parse_args()
    while True:
        prompt = input("Prompt: ")
        prompt = format_prompt(prompt)
        response = query_model(prompt, args.model, args)
        print(f"A: {response}".format(response))

if __name__ == "__main__":
    main()
