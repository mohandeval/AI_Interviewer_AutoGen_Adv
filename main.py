from teams.interviewer_team  import team_config, interview
import asyncio


async def main():
    job_position = "Software Engineer"
    team = await team_config(job_position)

    async for message in interview(team):
        print('-' * 70)
        print(message)


if __name__ == "__main__":
    asyncio.run(main())
 
 
''' 

async def main():
    job_position = "Software Engineer"
    interviewer = InterviewerAgent(
        name="Interviewer", role="Conducts interviews")
    team = await team_config(job_position)

 '''
 