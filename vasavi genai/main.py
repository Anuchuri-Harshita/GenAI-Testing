# import os
# from pathlib import Path
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI


# env_path = Path(__file__).parent / ".env"
# load_dotenv(dotenv_path=env_path)

# api_key = os.getenv("GROQ_API_KEY") 

# model = ChatOpenAI(
#     model="openai/gpt-oss-20b",
#     api_key=api_key,
# )
# prompt = "Give me 3 creative names for a coffee shop."
# response = model.invoke(prompt)
# print(response.content)



# import os
# from pathlib import Path
# from dotenv import load_dotenv

# from langchain_groq import ChatGroq
# import streamlit as st

# env_path = Path(__file__).parent / ".env"
# load_dotenv(dotenv_path=env_path)

# api_key = os.getenv("GROQ_API_KEY") 

# model = ChatGroq(model="openai/gpt-oss-20b")
# prompt = st.text_input("Enter your prompt")
# response = model.invoke(prompt)

# if st.button('submit'):
#     st.write(response.content)

import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GROQ_API_KEY") 

model = ChatGroq(model="openai/gpt-oss-20b")
#creating history of the chat
li=[]

while True:
    prompt = input("you:: ")
    li.append(prompt)
    result=model.invoke(li)
    li.append(result)
    print(result.content)
