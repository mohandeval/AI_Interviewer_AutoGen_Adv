import os


from dotenv import load_dotenv
load_dotenv()

OPEN_API_KEY = os.getenv("OPEN_API_KEY")

MODEL = os.getenv("MODEL", "gpt-3.5-turbo")
MAX_TURN = int(os.getenv("MAX_TURN", 5))
MAX_TURN_10 = int(os.getenv("MAX_TURN_10", 10))
TERMINATION_WORD = os.getenv("TERMINATION_WORD", "GOODBYE")
