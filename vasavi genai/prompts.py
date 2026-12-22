# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# model= ChatGroq(model="llama-3.3-70b-versatile")
# # prompt1 = [
# #     ("system", "you are a java developer"),
# #     ("user", "write a program to sort an array"),
# # ]
# prompt=[{'role':'system','content':'behave like a java developer'}
#          ,{'role':'user','content':'write a program to sort an array'}]
# # prompt3=prompt templet
# # prompt4=Dynamic prompt
# # result = model.invoke(prompt2)
# # while True:
# #     query = input("Enter your prompt: ")
# #     prompt=({'role':'user','content':query})
# #     result=model.invoke(prompt)
# #     print(result.content)
# li=[]
# while True:
#     query = input("Enter your prompt: ")
#     li.append(query)
#     result=model.invoke(li)
#     li.append(result)
#     print(li)
#     print(result.content)

# import streamlit as st

# from langchain_core.prompts import ChatPromptTemplate
# from langchain_groq  import ChatGroq
# from dotenv import load_dotenv
# load_dotenv()
# model=ChatGroq(model="openai/gpt-oss-20b")
# #prompt=ChatPromptTemplate([('system','you are a programmer'),('user','write a program to sort an array in {language}')])

# prompt2=ChatPromptTemplate([('system','you are a translator and please translate the following text into {language}'),('user','{topic}')])

# dropdown=st.selectbox('Select a language', ['telugu','hindi','english'])

# inp = st.text_input("Enter your prompt")
# #template=prompt.invoke({'language':'java'})
# chain=prompt2.invoke({'language':dropdown,'topic':inp})  
# response=model.invoke(chain)
# st.write(response.content)




#write an essay on {animal} in {no of lines} lines


# import streamlit as st

# from langchain_core.prompts import ChatPromptTemplate
# from langchain_groq  import ChatGroq
# from dotenv import load_dotenv
# load_dotenv()
# model=ChatGroq(model="openai/gpt-oss-20b")
# prompt3=ChatPromptTemplate([('system','you are a essay writer'),('user','write an essay on {animal} in {no_of_lines} lines')])
# dropdown=st.selectbox('Select an animal', ['dog','cat','elephant'])
# inp = st.text_input("Enter number of lines")
# chain=prompt3.invoke({'animal':dropdown,'no_of_lines':inp})
# response=model.invoke(chain)
# st.write(response.content)


# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# load_dotenv()
# model = ChatGroq(model="openai/gpt-oss-20b")
# history = []
# while True:
#     query=input('you::')
#     prompt=[{'role':'user','content':query}]
#     history.append(prompt)
#     response=model.invoke(prompt)
#     history.append(response)
#     print('AI::',response.content)

from langchain_groq import ChatGroq
import streamlit as st
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

st.write("Welcome to the Chat Application!")

