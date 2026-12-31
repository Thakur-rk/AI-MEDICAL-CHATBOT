
# from langchain_community.document_loaders import PyPDFLoader

# loader = PyPDFLoader("data/diabetes-.pdf")
# documents = loader.load()
# print(documents[0].page_content)
# print("Total pages:", len(documents))
# print("Metadata:", documents[0].metadata)
from langchain_community.vectorstores import FAISS

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader("data/diabetes-.pdf")

documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print("Total pages:", len(documents))
print("Total chunks:", len(chunks))
print("First chunk:", chunks[0].page_content)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector = embeddings.embed_query(chunks[0].page_content)

print("Vector dimensions:", len(vector))
print("First 10 values:", vector[:10])

vector_store = FAISS.from_documents(chunks, embeddings)

vector_store.save_local("faiss_index")

print("FAISS vector store created successfully")
print("Total stored vectors:", vector_store.index.ntotal)

query = input("Enter your medical question: ")

results = vector_store.similarity_search(query, k=3)

for i, result in enumerate(results):
    print("\nResult:", i + 1)
    print(result.page_content)
    print("Source:", result.metadata["source"])
    print("Page:", result.metadata["page"] + 1)


