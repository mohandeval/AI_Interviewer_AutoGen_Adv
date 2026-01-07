from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
from autogen_agentchat.base import TaskResult
import os


'''
async def interview(team):
    # running the interview
    async for message in team.run_stream(task='Start the interview with the first question ?'):
        if isinstance(message, TaskResult):
            message = f'Interview completed with result : {message.stop_reason}'
            yield message
        else:
            message = f'{message.source}:{message.content}'
            yield message

'''
