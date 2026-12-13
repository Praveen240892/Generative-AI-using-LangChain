from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

# DirectoryLoader sahi module se import kiya hai aur PyPDFLoader ka naam correct kiya hai
loader = DirectoryLoader(
    path="books", glob="*.pdf", loader_cls=PyPDFLoader
)

#docs = loader.load()
docs = loader.lazy_load()
#print(len(docs[0]))
for document in docs :
    print(document.metadata)