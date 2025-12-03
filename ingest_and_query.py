from setup import PROJECT_DIR,list_project_files
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext
from llama_index.core.node_parser import TokenTextSplitter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.faiss import FaissVectorStore
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.core import PromptTemplate
import faiss
from pathlib import Path
import dotenv
import os
import warnings
from gemini import ask_gemini

warnings.filterwarnings("ignore")

dotenv.load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

def ingest_files_and_query():

    project_files = list_project_files(PROJECT_DIR)
    # print(f"Found {len(project_files)} files in the project directory:")
    
    '''
    for file in project_files:
        print(file)
    '''

    reader = SimpleDirectoryReader(input_files=project_files)
    documents = reader.load_data()

    splitter = TokenTextSplitter(chunk_size=512, chunk_overlap=50)
    nodes = splitter.get_nodes_from_documents(documents)

    print("\nActivating RAG...")

    print(f"\nDocuments: {len(documents)} Nodes: {len(nodes)}")

    '''
    for doc in documents:
        print(f"Document: {doc.metadata.get('file_path')}, Length: {len(doc.text)} characters")
        print(f"Content:\n{doc.text}")
    '''

    embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

    faiss_index = faiss.IndexFlatL2(384)
    vector_store = FaissVectorStore(faiss_index=faiss_index)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    index = VectorStoreIndex.from_documents(
        documents,
        embed_model=embed_model,
        storage_context=storage_context,
        transformations=[splitter],
        store_text=True
    )

    user_query = input("\nAsk your query (Eg. What is the use of StrictMode in main.jsx?):  ")

    llm = GoogleGenAI(api_key=GOOGLE_API_KEY, model="gemini-2.0-flash")
    query_engine = index.as_query_engine(llm=llm, similarity_top_k=3)
    response = query_engine.query(user_query)
    print()
    print("-" * 20)
    print(f"\nResponse: {response}")
    print("-" * 20)
    

    llm_mode = input("\nContext not useful? Lets ask LLM (Y / N):  ")
    if llm_mode.strip() == "Y":

        user_query += " Answer briefly in atmost 3-4 sentences. Keep the language simple and easy to understand"
        
        print("\nQuerying Gemini...")

        response = ask_gemini(user_query)

        print("\nResponse:")
        print("-" * 20)
        print(response)
        print("-" * 20)

if __name__ == "__main__":
    ingest_files_and_query()
