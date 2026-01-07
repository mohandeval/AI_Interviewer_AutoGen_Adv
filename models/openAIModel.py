from config.settings import OPEN_API_KEY, MODEL, MAX_TURN, MAX_TURN_10, TERMINATION_WORD
from autogen_ext.models.openai import OPENAIChatCompletionClient

model_client = OPENAIChatCompletionClient(
    api_key=OPEN_API_KEY,
    model=MODEL,
    max_turn=MAX_TURN
)
