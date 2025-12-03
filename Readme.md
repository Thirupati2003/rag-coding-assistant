# RAG Based Coding Assistant

### Overview

While working on a project, we often get stuck at points where we want to figure out how a function has been implemented or how the imports-exports are working. This is where the coding assistant comes to use. You can ask queries related to functions, file imports, algorithms and what not or even ask it to generate a readme for your project.

### Tech Stack

Tech Stack: LlamaIndex, FAISS, Transformers, Gemini

Descriptive Tech Stack:

1. Parsing and Chunking: LlamaIndex
2. Embedding: sentence-transformers/all-MiniLM-L6-v2
3. Vector Storage: FAISS
4. LLM: Gemini-2.0-flash

### Implementation

1. We have currently added a basic React-Vite project in the root directory. All relevant files (excluding node_modules, package-lock.json) are parsed by SimpleDirectoryReader and then split into chunks of 512 tokens with an overlap of 50 tokens to maintain context.

2. Each chunk is mapped to a 384 dimensional dense vector space and stored in FAISS vector storage for efficient search and retrieval.

3. The user query is mapped to a vector and then top k (set at 3) searches are retrieved from the FAISS Index. This becomes the context for the LLM (Gemini) which finally gives response back to the user.

4. If the context is not sufficient, user can switch to LLM mode and ask the LLM to generate a response based on the query.

### Steps to run the project

1. Clone the repository.
   ```bash
   git clone https://github.com/aatifahmad123/rag-based-coding-assistant.git
   cd rag-based-coding-assistant
   ```
2. Create a virtual environment and activate it.
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the required packages.
   ```bash
   pip install -r requirements.txt
   ```
4. Set up your environment variables in a `.env` file based on the `.sample-env` file.
   ```bash
   cp .sample-env .env
   ```
5. Run the ingestion and query script.
   ```bash
   python ingest_and_query.py
   ```

### Contributions
Feel free to contribute to this project! If you have suggestions or improvements, please open an issue or submit a pull request.
