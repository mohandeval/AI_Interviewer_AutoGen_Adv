from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
from autogen_agentchat.base import TaskResult
import os


load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


async def team_config(job_position="Software Engineer"):

    model_client = OpenAIChatCompletionClient(
        model=OPENAI_MODEL,
        api_key=OPENAI_API_KEY,
    )

    # Defining our agent
    # 1. Interviewer Agent
    # 2. Candidate Agent (User Proxy)
    # 3. Career Coach Agent (Optional)

    # 1 Interviewer Agent
    interviewer = AssistantAgent(
        name="Interviewer",
        model_client=model_client,
        description=f"Agent that conducts interviews for the position of {job_position}.",
        system_message=f'''
        You are a professional interviewer for a {job_position} position.
        Ask one clear question at a time and Wait for user to respond. 
        Your job. is to continue and ask questions, don't pay any attention to career coach response. 
        Make sure to ask question based on Candidate's answer and your expertise in the field.
        Ask 3 questions in total covering technical skills and experience, problem-solving abilities, and cultural fit.
        After asking 3 questions, say 'TERMINATE' at the end of the interview.
        Make question under 50 words.
        '''
    )

    # 2 Candidate Agent (User Proxy)  This User proxy agent does not required a Model Since User is going to input the answers

    candidate = UserProxyAgent(
        name="Candidate",
        description=f"Agent that acts as a job candidate applying for the position of {job_position}."
    )

    # 3 Career Coach Agent
    career_coach = AssistantAgent(
        name="Career_Coach",
        model_client=model_client,
        description=f"Agent that provides feedback to the candidate after each interview question for {job_position} position.",
        system_message=f'''
        You are a career coach helping a candidate prepare for a {job_position} interview.
        After each question from the interviewer, provide concise advice (under 30 words) to help the candidate improve their responses.
        Focus on tips related to communication, confidence, and relevant skills.
        '''
    )

    termination_condition = TextMentionTermination(text="TERMINATE")

    # Setting up the Team with RoundRobinGroupChat
    team = RoundRobinGroupChat(
        participants=[interviewer, candidate, career_coach],
        termination_condition=TextMentionTermination(text="TERMINATE"),
        max_turns=5,
    )
    return team


async def interview(team):
    # running the interview
    async for message in team.run_stream(task='Start the interview with the first question ?'):
        if isinstance(message, TaskResult):
            message = f'Interview completed with result : {message.stop_reason}'
            yield message
        else:
            message = f'{message.source}:{message.content}'
            yield message
