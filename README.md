# Tips Hindawi University – PDF-Based RAG API

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about Tips Hindawi University using information extracted from a PDF document. The system combines semantic search with a Large Language Model (LLM) to retrieve relevant information and generate context-aware answers.

## Project Overview

This project implements a PDF-based Question Answering system using:

- **PDF Processing:** Extracting and splitting document text into smaller chunks.
- **Text Embeddings:** Converting document chunks and user questions into numerical vectors.
- **Vector Search:** Using FAISS to retrieve the most relevant document chunks.
- **LLM Generation:** Using Mistral to generate answers based on retrieved context.
- **API Deployment:** Exposing the RAG pipeline through FastAPI and ngrok.

## Architecture

```text
                PDF Document
                      |
                      v
               Text Extraction
                      |
                      v
                Text Chunking
                      |
                      v
           SentenceTransformer Model
                      |
                      v
              Text Embeddings
                      |
                      v
                FAISS Index
                      |
                      |
              User Question
                      |
                      v
                FastAPI API
                      |
                      v
           Question Embedding
                      |
                      v
             FAISS Retrieval
                      |
                      v
             Relevant Chunks
                      |
                      v
              Prompt Creation
                      |
                      v
                Mistral LLM
                      |
                      v
              Generated Answer
                      |
                      v
               JSON Response
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyPDF2 | PDF text extraction |
| SentenceTransformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector similarity search |
| Mistral Nemo Instruct | Answer generation |
| Hugging Face Transformers | Loading and running the LLM |
| FastAPI | REST API development |
| Pyngrok | Exposing the API through a public URL |
| Kaggle Notebooks | Development and execution environment |

## How It Works

### 1. Document Processing
- Extract text from the university PDF document.
- Split the extracted text into smaller chunks.
- Prepare the chunks for embedding generation.

### 2. Embedding Generation
Use the SentenceTransformer model:

`sentence-transformers/all-MiniLM-L6-v2`

to convert document chunks into numerical vector representations.

### 3. Vector Database and Retrieval
- Create a FAISS index using `IndexFlatL2`.
- Store the document embeddings in the index.
- Convert incoming questions into embeddings.
- Retrieve the top 3 most relevant chunks using similarity search.

### 4. Answer Generation
The retrieved chunks are combined into a context and passed to Mistral Nemo Instruct.

The model generates an answer based on the retrieved information.

The prompt instructs the model to avoid answering questions using information outside the provided context.

### 5. API Integration
FastAPI exposes a POST endpoint that accepts user questions and returns generated answers and retrieved chunks.

ngrok provides a public URL to access the API.

## API Usage

### Endpoint

`POST /ask`

### Request Body

```json
{
    "question": "Where is Tips Hindawi University located?"
}
```

### Example Response

```json
{
    "question": "Where is Tips Hindawi University located?",
    "answer": "The university is located in ...",
    "retrieved_chunks": [
        "Relevant document text..."
    ]
}
```



### Swagger Documentation

After launching the FastAPI application, access:

`YOUR_NGROK_URL/docs`

This opens the interactive Swagger UI, where you can test the API.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Set your Hugging Face and ngrok credentials where required.

Do not upload API tokens or credentials to GitHub.

### 4. Run the notebook

Open the notebook in Kaggle and execute the cells in order:

1. Install and import dependencies.
2. Load the Mistral model and tokenizer.
3. Extract and process the PDF document.
4. Generate embeddings and build the FAISS index.
5. Define the retrieval and generation functions.
6. Initialize FastAPI.
7. Start Uvicorn and expose the API using ngrok.





## Key Learning Outcomes

- Building an end-to-end RAG pipeline.
- Working with embedding models and vector similarity search.
- Integrating an open-source LLM into a question-answering application.
- Developing REST APIs using FastAPI.
- Exposing locally running applications through ngrok.
