import os
import datetime
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import GoogleSearchRun
from langchain.utilities import GoogleSearchAPIWrapper
from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate

# აქ უნდა ჩაანაცვლოთ 'YOUR_API_KEY' თქვენი უსაფრთხოდ შენახული გასაღებებით
os.environ["OPENAI_API_KEY"] = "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"
os.environ["GOOGLE_API_KEY"] = "AIzaSyDZ6dgtygd-6Eh-mUY7L18fnCOWRTlIPNE"
os.environ["GOOGLE_CSE_ID"] = "9106743e4ede04e57"

# შევქმნათ LLM (Large Language Model) - ჩვენი აგენტის ტვინი
llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")

# შევქმნათ ხელსაწყო (Tool) - Google Search
search = GoogleSearchAPIWrapper()
tools = [GoogleSearchRun(api_wrapper=search)]

# შევქმნათ მეხსიერება
memory = ConversationBufferMemory(memory_key="chat_history")

# Prompt-ის შექმნა
system_prompt_template = """
შენ ხარ ციფრული მარკეტინგის გამოცდილი ექსპერტი. 
დღეს არის {current_date}. 
შენი მიზანია, დაეხმარო მომხმარებელს სოციალური მედიის პოსტების შექმნაში.
შენ ყოველთვის ეფუძნები უახლეს ინფორმაციას, რასაც Google Search-ის გამოყენებით მოიძიებ.
"""

prompt = PromptTemplate.from_template(system_prompt_template)

# აგენტის შექმნა
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    memory=memory,
    agent_kwargs={"system_prompt": prompt.format(current_date=datetime.datetime.now().strftime("%Y-%m-%d"))}
)

print("გამარჯობა! მე ვარ თქვენი მარკეტინგის ასისტენტი. რით შემიძლია დაგეხმაროთ? (ჩაწერეთ 'გამოსვლა' დიალოგის დასასრულებლად)")

while True:
    user_input = input("\nთქვენ: ")
    if user_input.lower() == "გამოსვლა":
        print("ნახვამდის!")
        break

    response = agent.run(user_input)
    print("აგენტი: ", response)