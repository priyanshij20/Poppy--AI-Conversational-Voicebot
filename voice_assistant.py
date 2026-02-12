import os
from dotenv import load_dotenv

load_dotenv()

AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")

if not AGENT_ID or not API_KEY:
    raise RuntimeError("AGENT_ID and API_KEY must be set in the environment")

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

# ---- Client ----
client = ElevenLabs(api_key=API_KEY)

# ---- Callbacks ----
def print_agent_response(response: str):
    print(f"Agent: {response}")

def print_interrupted_response(original: str, corrected: str):
    print(f"Agent interrupted, truncated response: {corrected}")

def print_user_transcript(transcript: str):
    print(f"User: {transcript}")

# ---- Conversation ----
conversation = Conversation(
    client=client,
    agent_id=AGENT_ID,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=print_agent_response,
    callback_agent_response_correction=print_interrupted_response,
    callback_user_transcript=print_user_transcript,
)

conversation.start_session()
