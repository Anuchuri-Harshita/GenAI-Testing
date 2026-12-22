#RAG
#step1: import text loader from langchain_document_loader
from langchain_community.document_loaders import TextLoader
#step2:text loader->file name
loader=TextLoader("cricket.txt")
#step3:upload the file
result=loader.load()
#step4 :show the file content
# print(result)

# from langchain_community.document_loaders import CSVLoader
# loader=CSVLoader(file_path="SampleSuperstore.csv")
# result=loader.load()
# print(type(result))
# print(result[0])

 
# from langchain_community.document_loaders import PyPDFLoader
# loader=PyPDFLoader("C:\\Users\\A.V SRI HARSHITA\\Downloads\\python_internship_doc-1-3.pdf")
# result=loader.load()
# (result)

# from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
# loader=DirectoryLoader(
#     path='C:\\Users\\A.V SRI HARSHITA\\OneDrive\\Desktop\\GENAI TESTING\\vasavi genai\\New folder',
#     glob='*.pdf',
#     loader_cls=PyPDFLoader,
# )
# result=loader.lazy_load()#lazy loader uploads the all the documents one by one.
# # for i in result:
# #     print(i)
# print(type(result))

#splitting
# import streamlit as st
# from langchain_text_splitters import CharacterTextSplitter
# splitter=CharacterTextSplitter(
#     chunk_size=25,
#     chunk_overlap=10
# )
# docs=splitter.split_documents(result)
# st.write(docs)

from langchain_text_splitters import RecursiveCharacterTextSplitter
splitter=RecursiveCharacterTextSplitter(
    chunk_size=250,
    chunk_overlap=10
)
docs=splitter.split_documents(result)
print(docs)
