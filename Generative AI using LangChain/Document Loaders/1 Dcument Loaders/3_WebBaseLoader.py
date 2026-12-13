from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

# .env file ko load karta hai taaki OpenAI API key fetch ki ja sake
load_dotenv()

# OpenAI ka ChatOpenAI model initialize kiya
model = ChatOpenAI(model="gpt-4o-mini")

# Prompt ka structure define kiya (lowercase keys: question, text)
prompt = PromptTemplate(
    template="Answer the following question \n {question} from the following text - \n {text} ",
    input_variables=["question", "text"],
)

# Output parser banaya jo LLM response ko clean string me convert kareगा
parser = StrOutputParser()

# WebBaseLoader URL ke sath initialize kiya
url = "https://www.flipkart.com/apple-iphone-17-lavender-256-gb/p/itm5c650337c09ee?pid=MOBHQV9YDG7CGRAM&lid=LSTMOBHQV9YDG7CGRAMOQWOKL&marketplace=FLIPKART&q=oiphon&store=tyy%2F4io&spotlightTagId=default_BestsellerId_tyy%2F4io&srno=s_1_1&otracker=search&otracker1=search&fm=Search&iid=1b196973-3784-41ee-9e73-872c7a3949f1.MOBHQV9YDG7CGRAM.SEARCH&ppt=sp&ppn=sp&ssid=i0an6tauts0000001793063549516&qH=05847625e362ce09&ov_redirect=true"
loader = WebBaseLoader(url)
docs = loader.load()

# LangChain expression language (LCEL) chain banayi
chain = prompt | model | parser

# Invoke karte waqt keys ko exact match kiya ('question' aur 'text')
result = chain.invoke(
    {
        "question": "What product details with name ",
        "text": docs[0].page_content,
    }
)
print(result)