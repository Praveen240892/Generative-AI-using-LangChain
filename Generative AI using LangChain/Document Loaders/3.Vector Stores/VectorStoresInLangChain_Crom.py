import getpass
import os
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

# 1. SETUP ENVIRONMENT & API KEY
# Prompt for the OpenAI API key to authenticate embedding requests
if "OPENAI_API_KEY" not in os.environ:
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter your OpenAI API Key: ")

# 2. INITIALIZE EMBEDDINGS & CHROMADB
# Initialize the embedding model and point the vector store to a directory to persist data
embeddings = OpenAIEmbeddings()
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db",
    collection_name='sample'
)

# 3. CREATE DOCUMENTS
# Define the raw document data using LangChain's Document schema
doc1 = Document(page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history.", metadata={"team": "Royal Challengers Bangalore"})
doc2 = Document(page_content="Rohit Sharma is the most successful captain in IPL history.", metadata={"team": "Mumbai Indians"})
doc3 = Document(page_content="MS Dhoni, famously known as Captain Cool, has led Chennai Super Kings.", metadata={"team": "Chennai Super Kings"})
doc4 = Document(page_content="Jasprit Bumrah is considered one of the best fast bowlers in T20 cricket.", metadata={"team": "Mumbai Indians"})
doc5 = Document(page_content="Ravindra Jadeja is a dynamic all-rounder who contributes with both bat and ball.", metadata={"team": "Chennai Super Kings"})

docs = [doc1, doc2, doc3, doc4, doc5]

# 4. ADD DOCUMENTS TO VECTOR STORE
# This converts texts to embeddings and registers them in the database, returning unique IDs
inserted_ids = vector_store.add_documents(docs)
print("Inserted Document IDs:", inserted_ids)

# 5. RETRIEVE & VIEW ALL STORED DATA
# Fetch stored details (embeddings, actual documents, and metadata)
stored_data = vector_store.get(include=['embeddings', 'documents', 'metadatas'])
print("\nTotal documents currently in store:", len(stored_data['ids']))

# 6. SEMANTIC SIMILARITY SEARCH WITH DISTANCE SCORES
# Find the top 2 documents closest to the query
query_results = vector_store.similarity_search_with_score(query='Who among these are a bowler?', k=2)
print("\nQuery Results (Top 2):", [(doc.page_content, score) for doc, score in query_results])

# 7. METADATA FILTERING
# Narrow down results to match specifically metadata fields
filtered_results = vector_store.similarity_search_with_score(query="", filter={"team": "Chennai Super Kings"})
print("\nFiltered Results (CSK Team Only):", [doc.page_content for doc, _ in filtered_results])

# 8. UPDATE AN EXISTING DOCUMENT
# Replace an old document version with an updated Document payload
target_id = inserted_ids[0]  # Let's target the first document
updated_doc = Document(
    page_content="Virat Kohli, the former captain of RCB, is renowned for holding the record for the most runs in IPL history.",
    metadata={"team": "Royal Challengers Bangalore"}
)
vector_store.update_documents(ids=[target_id], documents=[updated_doc])
print(f"\nUpdated document at ID: {target_id}")

# 9. DELETE A DOCUMENT
# Remove data points using their unique database ID
vector_store.delete(ids=[target_id])
print(f"\nDeleted document at ID: {target_id}")