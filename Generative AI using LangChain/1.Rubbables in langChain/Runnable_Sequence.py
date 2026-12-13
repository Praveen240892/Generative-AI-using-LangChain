from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import  RunnableSequence
load_dotenv()

Prompt1 = PromptTemplate(
    template ='Write a joke about {topic}',
    input_variables=['topic']
)
model= ChatOpenAI()
parser= StrOutputParser()
chain=RunnableSequence(Prompt1,model,parser)
print(chain.invoke ({'topic':'AI'}))

# I want to create summry joke or explanin

Prompt2=PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)
chain = RunnableSequence(Prompt1,model,parser, Prompt2,model, parser)

print(chain.invoke({'topic':'AI'}))                           