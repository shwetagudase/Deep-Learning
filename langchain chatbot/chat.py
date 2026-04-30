from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please response to the user queries"),
        ("user","Question:{question}")
    ]
)

# ollama LLAma2 LLm 
llm=Ollama(model="llama3.2:3b")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser
