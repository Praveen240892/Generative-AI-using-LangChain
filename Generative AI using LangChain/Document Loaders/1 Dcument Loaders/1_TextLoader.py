# Environment variables (.env file se API keys load karne ke liye)
from dotenv import load_dotenv

# Text file ko load karne ke liye TextLoader import kiya
from langchain_community.document_loaders import TextLoader

# Model ke output ko standard string me parse karne ke liye StrOutputParser import kiya
from langchain_core.output_parsers import StrOutputParser

# Prompt templates banane ke liye PromptTemplate import kiya
from langchain_core.prompts import PromptTemplate

# OpenAI ke chat models ke sath interact karne ke liye ChatOpenAI import kiya
from langchain_openai import ChatOpenAI

# .env file ko load karta hai taaki OpenAI API key fetch ki ja sake
load_dotenv()

# OpenAI ka ChatOpenAI model initialize kiya (active model: gpt-4o-mini use kar rahe hain)
model = ChatOpenAI(model="gpt-4o-mini")

# Prompt ka structure define kiya jisme {poem} ek placeholder hai
prompt = PromptTemplate(
    template="Write a summary for the following poem - \n{poem}\n\nSummary:",
    input_variables=["poem"],
)

# Output parser banaya jo LLM response ko clean string me convert karega
parser = StrOutputParser()

# TextLoader ko file ka absolute path aur encoding dekar initialize kiya
loader = TextLoader(
    r"C:\Users\user\Desktop\Study Material\Longchain\Document Loaders\1 Dcument Loaders\cricket.txt",
    encoding="utf-8",
)

# File ko load karke documents ki list (`docs`) me store kiya
docs = loader.load()

# LangChain expression language (LCEL) ka use karke prompt, model, aur parser ko pipe (|) operator se joda
chain = prompt | model | parser

# Chain ko invoke kiya, jisme cricket.txt ki content (`docs[0].page_content`) ko {poem} ki jagah pass kiya aur result print kiya
print(chain.invoke({"poem": docs[0].page_content}))