# Simple script for querying an LLM

Place your API keys in a file called `.env`, formatted as: `OPENAI_API_KEY=...`.

Install libraries such as litellm:
```python -m pip install litellm```

Launch the script:
```python query_model.py --model=gpt-5```

Supported models can be found [here](https://docs.litellm.ai/docs/providers).