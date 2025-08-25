import argparse
from pathlib import Path

import litellm
from dotenv import load_dotenv

litellm.drop_params = True


def get_cli() -> argparse.ArgumentParser:
    """Set up and return the command line argument parser."""
    parser = argparse.ArgumentParser(description="Prompt LLMs")
    parser.add_argument("--temperature", type=float, default=1., help="Temperature for LLM decoding.")
    parser.add_argument("--model", type=str, required=True, help="Model name to query")
    parser.add_argument("--context_length", type=int, default=8192, help="Context length.")

    return parser

def format_prompt(prompt: str, history: str) -> list[dict[str, str]]:
    return [{"role": "user", "content": history + prompt}]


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
    history = ""
    while True:
        prompt = input("Prompt: ")
        prompt_formatted = format_prompt(prompt, history)
        response = query_model(prompt_formatted, args.model, args)
        history = (history + prompt + response)[-args.context_length:]
        print(f"A: {response}".format(response))

if __name__ == "__main__":
    main()
