from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from typing import Annotated,List

class State(TypedDict):
    """
    Represent the stucture of the state used in the graph
    """
    messages: Annotated[List,add_messages]
