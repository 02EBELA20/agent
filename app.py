import os
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import DuckDuckGoSearchRun
from langchain.utilities import DuckDuckGoSearchAPIWrapper
from langchain.memory import ConversationBufferMemory
from langchain.tools import Tool
from langchain.chains import LLMMathChain

# --- კონფიგურაცია და ინიციალიზაცია ---

os.environ["OPENAI_API_KEY"] = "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"
os.environ["GOOGLE_API_KEY"] = "AIzaSy..."
os.environ["GOOGLE_CSE_ID"] = "9106743e4ede04e57"

# აგენტის ინიციალიზაციის ფუნქცია
def get_agent():
    llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")

    search_tool = DuckDuckGoSearchRun(api_wrapper=DuckDuckGoSearchAPIWrapper())
    
    llm_math_chain = LLMMathChain(llm=llm, verbose=False)
    calculator_tool = Tool.from_function(
        func=llm_math_chain.run,
        name="Calculator",
        description="useful for when you need to answer questions about math"
    )

    def write_to_file(file_path: str, content: str) -> str:
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(content)
            return f"Successfully wrote to file: {file_path}"
        except Exception as e:
            return f"Error writing to file: {e}"

    write_file_tool = Tool.from_function(
        func=write_to_file,
        name="File_Writer",
        description="useful for when you need to write content to a file. The first argument is the file path and the second is the content to write."
    )

    tools = [search_tool, calculator_tool, write_file_tool]
    memory = ConversationBufferMemory(memory_key="chat_history")
    
    agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION, # ეს სტრიქონი შეცვალეთ
    verbose=False,
    memory=memory,
)
    return agent

# --- Streamlit ინტერფეისი ---

st.set_page_config(page_title="AI მარკეტინგის ასისტენტი")
st.header("🤖 AI მარკეტინგის ასისტენტი")
st.write("გამარჯობა! მე ვარ თქვენი მარკეტინგის ასისტენტი. რით შემიძლია დაგეხმაროთ?")

if "agent" not in st.session_state:
    st.session_state.agent = get_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("როგორ შემიძლია დაგეხმაროთ?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("ვეძებ..."):
            response = st.session_state.agent.run(prompt)
            st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})