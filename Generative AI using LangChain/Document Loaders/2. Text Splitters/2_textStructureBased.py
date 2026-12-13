from langchain_text_splitters import RecursiveCharacterTextSplitter

text = "my name is praveen ,i am 35 years old . I live in bangalore , how are you ?"
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=0)
chunks = splitter.split_text(text)

print(len(chunks))
print(chunks)