# task: create a genai model using chatprompttemplate and deploy over streamlit and include a dropdown

import os
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# create a model using ChatGroq
model = ChatGroq(
    model="openai/gpt-oss-20b",
    groq_api_key=GROQ_API_KEY
)

# step 3: create a prompt
prompt = ChatPromptTemplate.from_messages([
    ('system', 'You are a language translator and please translate into {language}'),
    ('user', '{text}')
])

# step 4: create dropdown
language = st.selectbox(
    "Select your target language:",
    ["Telugu", "Hindi", "French", "Spanish", "German", "English"]
)

text = st.text_area("Enter text to translate:")

# step 5: generate response
if st.button("Translate"):

    if not GROQ_API_KEY:
        st.error("Groq API key not found. Check your .env file.")

    elif text.strip():

        # create chain
        chain = prompt | model

        # invoke model
        result = chain.invoke({
            "language": language,
            "text": text
        })

        # display output
        st.subheader("Translation:")
        st.success(result.content)

    else:
        st.warning("Please enter some text!")