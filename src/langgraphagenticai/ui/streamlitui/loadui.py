import streamlit as st
import os

from src.langgraphagenticai.ui.uiconfigfile import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config=Config()
        self.user_controls={}

    def load_streamlit_ui(self):
        st.set_page_config(page_title="💬 " + self.config.get_pageTitle(),layout="wide")
        st.header("😎 "+self.config.get_pageTitle())

        with st.sidebar:
            # Get options from config class
            llm_options=self.config.get_llm_options()
            usecase_options=self.config.get_usecase_options()


            # LLM selection and create a side bar
            self.user_controls["selected_llm"]=st.selectbox("Select LLM",llm_options)

            if self.user_controls["selected_llm"] == 'Groq':
                #model selection
                model_options= self.config.get_groqmodel_options()
                self.user_controls["selected_groq_model"]=st.selectbox("Select Model",model_options)
                self.user_controls["GROQ_API_KEY"]=st.session_state["GROQ_API_KEY"]=st.text_input("API Key",type="password")
                # validate API Key
                if not self.user_controls["GROQ_API_KEY"]:
                    st.warning(" ⚠️ Please enter GROQ API to proceed. Don't hav? refer : https://console.groq.com/")

            ## Use case selection
            self.user_controls["selected_usecase"]=st.selectbox("Select Usecases",usecase_options)

            if self.user_controls["selected_usecase"] == "Chatbot With Web":
                os.environ["TAVILY_API_KEY"]=self.user_controls["TAVILY_API_KEY"]=st.session_state["TAVILY_API_KEY"]=st.text_input("TAVILY API KEY",type="password")
                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning(" ⚠️ Please enter your TAVILY_API_KEY key to proceed")



        return self.user_controls



            


