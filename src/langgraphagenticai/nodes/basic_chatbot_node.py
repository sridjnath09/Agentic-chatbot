from src.langgraphagenticai.states.state import State

class basicChatbotNodes:
    """
    Basic chatbot login implementation"""

    def __init__(self,model):
        self.llm=model

    def process(self,state:State)->dict:
        """process input and return a chatbot response"""
        return {"messages":self.llm.invoke(state["messages"])}   