import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# აქ უნდა ჩაანაცვლოთ 'YOUR_API_KEY' თქვენი უსაფრთხოდ შენახული გასაღებით
os.environ["OPENAI_API_KEY"] = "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"

# ვქმნით მოდელის ობიექტს LangChain-ის გამოყენებით
chat_model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# ვუგზავნით შეკითხვას
response = chat_model.invoke([
    HumanMessage(content="რა არის ხელოვნური ინტელექტი?")
])

# ვბეჭდავთ პასუხს
print(response.content)