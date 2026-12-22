# 1.language framework(langchain)
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
# 2.llm-> api key (open ai/groq/hugging face/gemini/anthropic)
#prompts in langchain
llm=ChatOpenAI(model="gpt-4o")
# 3.user query(prompt)
while True:
   s_inp=input('enter system context:')
   u_inp=input('enter user context')
   prompt=[{'role':'system','content':s_inp},{'role':'user','content':u_inp}]
   result=llm.invoke(prompt)
   print(result.content)