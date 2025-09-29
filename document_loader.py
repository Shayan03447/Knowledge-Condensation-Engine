from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
print("GROQ_API_KEY =", os.getenv("GROQ_API_KEY"))

model=ChatGroq(model="gemma2-9b-it",api_key=os.getenv("GROQ_API_KEY"))


prompt=PromptTemplate(
    template='Write the summary for the following poem - \n {poem}',
    input_variables=['poem']
)
parser=StrOutputParser()

loader=TextLoader("cricket.txt",encoding="utf-8")
docs=loader.load()

chain = prompt | model | parser
print(chain.invoke({'poem':docs[0].page_content}))