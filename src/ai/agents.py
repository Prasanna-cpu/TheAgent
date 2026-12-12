from os import name

from langchain.agents import create_agent
from ai.llms import get_open_ai_model
from ai.tools.documents import document_tools
from ai.tools.movie_discovery import movie_discovery_tools


def get_agent(checkpointer=None):

    model = get_open_ai_model()

    return create_agent(
        model=model,
        tools=document_tools,
        checkpointer=checkpointer,
        system_prompt="You are a helpful assistant in managing users documents in this app",
        name="get-document-assistant"
    )


def get_movie_discovery_agent(checkpointer=None):
    model = get_open_ai_model()

    agent = create_agent(
        model=model,
        tools=movie_discovery_tools,
        checkpointer=checkpointer,
        system_prompt="You are a helpful assistant in finding and discovering information about movies",
        name="movie-discovery-assistant"
    )
    return agent