# AutoGen-Style Roleplay Graph

> Multi-turn assistant/user_proxy exchange — hand-rolled AutoGen pattern.

Simulates an AutoGen-style multi-turn conversation where 'assistant' and 'user_proxy' roles alternate for three turns. Hand-rolled so no AutoGen dependency is required. The README explains the parallel to real AutoGen ConversableAgent patterns.

This is a **learning exercise / pattern demo, not a production system.** The default
`MockLLM` returns deterministic canned responses so the agent loop is fully runnable
without any API keys.

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
```

## Sample Output

```
assistant: OK.
user_proxy: Got it.
assistant: OK.
```

## Architecture

Loop 3 turns; alternate role labels; collect replies into transcript.


```
turn 0 (assistant) -> turn 1 (user_proxy) -> turn 2 (assistant) -> joined transcript
```


## Notes

- Uses a deterministic `MockLLM` by default. To swap in a real provider:
  ```python
  from src.mock_llm import MockLLM
  llm = MockLLM.with_real_llm(provider="openai")  # requires OPENAI_API_KEY env var
  ```
- License: MIT.
- Inspired by patterns from the agentic-AI ecosystem; original implementation.
