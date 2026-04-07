from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama3-8b-8192", temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Tu es un assistant utile. Réponds en français."),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()

if __name__ == "__main__":
    question = "Explique ce qu'est LangChain en 3 phrases."
    response = chain.invoke({"question": question})
    print(response)