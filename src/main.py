"""Entry point for autogen-roleplay-graph.

Run: ``python -m src.main``
"""
from __future__ import annotations

from src.agent import RolePlayGraph
from src.mock_llm import MockLLM


def main() -> None:
    llm = MockLLM(seed=79)
    agent = RolePlayGraph(llm=llm)
    print(agent.run('Let us roleplay a product review.'))


if __name__ == "__main__":
    main()
