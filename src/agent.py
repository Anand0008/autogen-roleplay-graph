"""RolePlayGraph — Alternates assistant/user_proxy roles for 3 turns."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RolePlayGraph:
    llm: object  # MockLLM or real-LLM wrapper

    def run(self, user_input: str) -> str:
        turns = []
        for i in range(3):
            role = 'assistant' if i % 2 == 0 else 'user_proxy'
            reply = self.llm.respond(f'{role} turn {i}: {user_input}')
            turns.append(f'{role}: {reply}')
        return '\n'.join(turns)
