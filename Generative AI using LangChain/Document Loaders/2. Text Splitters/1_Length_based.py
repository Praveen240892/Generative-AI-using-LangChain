from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

# Sahi class name (PyPDFLoader) use kiya hai
loader = PyPDFLoader('dl-curriculum.pdf')
documents = loader.load()

# Sahi class name (CharacterTextSplitter) aur parameters diye hain
splitter = CharacterTextSplitter(
    chunk_size=100, chunk_overlap=0, separator=''
)

# Documents ko chunks me divide karne ke liye split_documents method chalayein
chunks = splitter.split_documents(documents)
print(f'Total chunks created: {len(chunks)}')
print(chunks[1].page_content)  # Pehle chunk ka content dekhne ke liye