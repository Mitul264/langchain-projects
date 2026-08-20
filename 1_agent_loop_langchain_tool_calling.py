from dotenv import load_dotenv

from langchain.messages import HumanMessage, SystemMessage, ToolMessage
from langchain.tools import tool
from langchain.chat_models import init_chat_model

MAX_ITERATIONS = 10
MODEL = ""

load_dotenv()
