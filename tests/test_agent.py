"""Smoke tests for autogen-roleplay-graph."""
from src.agent import RolePlayGraph
from src.mock_llm import MockLLM


def _agent():
    return RolePlayGraph(llm=MockLLM(seed=42))


def test_three_turns():
    agent = _agent()
    _result = agent.run("topic")
    assert _result.count('\n') == 2


def test_three_llm_calls():
    agent = _agent()
    _result = agent.run("x")
    assert agent.llm.call_count == 3


