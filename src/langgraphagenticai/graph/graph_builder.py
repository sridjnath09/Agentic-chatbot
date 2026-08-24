from langgraph.graph import StateGraph,START,END
from src.langgraphagenticai.states.state import State
from src.langgraphagenticai.nodes.basic_chatbot_node import basicChatbotNodes

class GraphBuilder:
    def __init__(self,model):
        self.llm=model
        self.graph_builder=StateGraph(State)


    def basic_Chatbot_build_graph(self):
        """
        Builds a basic chatbot grpah using LangGraph.
        This method initializes a chatbot node using the BasicChatbotnode class
        and integrates it into the graph.The chatbot node is set as both the entry and exit point of the graph

        """
        self.basic_chatbot_node=basicChatbotNodes(self.llm)
        self.graph_builder.add_node("chatbot",self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END)

    def setup_graph(self,usecase:str):
        """set up the graph for the selected use case"""

        if usecase == "Basic Chatbot":
            self.basic_Chatbot_build_graph()

        return self.graph_builder.compile()  
    
