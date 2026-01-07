import pytest


def test_interviewer_agent():
    from agents.interviewer_agent import InterviewerAgent
    agent = InterviewerAgent()
    assert agent is not None
    