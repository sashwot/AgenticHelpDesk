# AgenticHelpDesk

A local AI-powered IT help desk assistant that combines large language models, Retrieval-Augmented Generation (RAG), semantic search, and conversation memory to provide enterprise IT troubleshooting guidance.

AgenticHelpDesk runs locally using Ollama, eliminating the need for paid external LLM APIs.

## Key Features

- **AI-Powered IT Support:** Provides step-by-step troubleshooting guidance for common enterprise IT problems.
- **Retrieval-Augmented Generation:** Retrieves relevant troubleshooting procedures from a local knowledge base.
- **Semantic Search:** Implements cosine similarity search using 768-dimensional document and query embeddings.
- **Persistent Vector Storage:** Stores document embeddings, content, and metadata in SQLite.
- **Conversation Memory:** Maintains user updates throughout a troubleshooting session.
- **Automated Data Ingestion:** Loads Markdown documents, generates chunks and embeddings, and populates the database.
- **Usage Monitoring:** Records token consumption, retrieval latency, generation time, and request status.
- **Security-Oriented Instructions:** Includes safeguards for credential handling, cybersecurity incidents, and enterprise security policies.
- **Local Deployment:** Runs without paid cloud services or external LLM APIs.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Llama 3.2:1b |
| LLM Runtime | Ollama |
| LLM Interface | LiteLLM |
| Embedding Model | Nomic Embed Text |
| Database | SQLite |
| Retrieval Algorithm | Cosine Similarity |
| Knowledge Base | Markdown |
| Configuration | Python-dotenv |
| User Interface | Command-Line Interface |

## System Architecture

```mermaid
flowchart TD
    A[IT Knowledge Base] --> B[Document Loader]
    B --> C[Document Chunking]
    C --> D[Nomic Embedding Model]
    D --> E[(SQLite Database)]

    F[User Question] --> G[Application Controller]
    G --> H[Query Embedding]
    H --> I[Cosine Similarity Search]
    E --> I
    I --> J[Relevant Documents]
    G --> K[Conversation Memory]
    J --> L[Prompt Builder]
    K --> L
    L --> M[LiteLLM]
    M --> N[Ollama - Llama 3.2]
    N --> O[IT Support Response]
    N --> P[Usage Logging]
    O --> F
```

## Knowledge Base

The knowledge base contains eight Markdown documents organized into 27 troubleshooting chunks.

| Document | Topics |
|---|---|
| authentication.md | Password resets, account lockouts, MFA |
| cybersecurity.md | Phishing, ransomware, credential exposure |
| email.md | Outlook and email connectivity |
| hardware.md | Power, overheating, monitors, USB devices |
| network.md | Wi-Fi, DNS, internet connectivity |
| printer.md | Printing failures, offline printers, paper jams |
| software.md | Performance, application crashes, installation, storage |
| vpn.md | VPN connectivity and disconnections |

## RAG Pipeline

### Document Ingestion

1. Load Markdown documents from the knowledge base.
2. Split documents into topic-specific chunks.
3. Generate 768-dimensional embeddings using Nomic Embed Text.
4. Store embeddings, document content, and metadata in SQLite.
5. Refresh the stored knowledge base when ingestion is rerun.

### Semantic Retrieval

1. Receive the user's IT support question.
2. Generate a query embedding.
3. Calculate cosine similarity against stored document embeddings.
4. Rank documents by similarity.
5. Retrieve the highest-ranking knowledge base chunks.

### Response Generation

The retrieved context and previous user updates are combined into an augmented prompt. LiteLLM sends the request to Ollama, which generates a troubleshooting response using the local Llama model.

## Project Structure

```text
AgenticHelpDesk/
├── knowledge_base/
│   ├── authentication.md
│   ├── cybersecurity.md
│   ├── email.md
│   ├── hardware.md
│   ├── network.md
│   ├── printer.md
│   ├── software.md
│   └── vpn.md
├── rag/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── prompt_builder.py
├── vector_db/
│   └── knowledge_base.db
├── app.py
├── ingest.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

The SQLite database is generated locally during ingestion.

## Installation

### Prerequisites

- Python 3
- Ollama
- Git

### 1. Clone the repository

```bash
git clone https://github.com/sashwot/AgenticHelpDesk.git
cd AgenticHelpDesk
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download Ollama models

```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

### 5. Start Ollama

```bash
ollama serve
```

Skip this step if Ollama is already running.

### 6. Configure environment variables

```bash
cp .env.example .env
```

Environment configuration:

```ini
MODEL_NAME=llama3.2:1b
api_base=http://localhost:11434
EMBEDDING_MODEL=nomic-embed-text
VECTOR_DB_PATH=./vector_db/knowledge_base.db
KNOWLEDGE_BASE_PATH=./knowledge_base
TOP_K=1
```

## Running the Application

### Initialize the knowledge base

```bash
python ingest.py
```

### Verify database storage

```bash
python -m rag.vector_store
```

### Run semantic retrieval independently

```bash
python -m rag.retriever
```

### Launch the IT help desk assistant

```bash
python app.py
```

Enter an IT support question to begin troubleshooting. Type `exit` to terminate the session.

## Example Support Questions

- My laptop cannot connect to Wi-Fi.
- I forgot my company password.
- My VPN keeps disconnecting.
- My external monitor is not working.
- Microsoft Outlook is not receiving emails.
- My computer may be infected with ransomware.

## Usage Monitoring

The application records operational metrics in a local `usage.log` file.

Logged metrics include:

- Model name
- RAG status
- Retrieved document IDs
- Input and output tokens
- Total token consumption
- Retrieval latency
- Generation latency
- End-to-end response time
- Request status

View recent logs:

```bash
tail -n 5 usage.log
```

## Application Limitations

- The local language model may produce incomplete or inaccurate troubleshooting instructions.
- Semantic retrieval may return unrelated documents.
- Conversation memory is limited to the current session.
- SQLite-based similarity search scans stored embeddings and is intended for smaller knowledge bases.
- The knowledge base contains demonstration procedures rather than organization-specific IT policies.
- The assistant provides guidance and does not directly execute commands on employee devices.

## Future Improvements

- FastAPI backend and REST API endpoints
- Web-based user interface
- Hybrid semantic and keyword retrieval
- Document reranking
- Structured troubleshooting state management
- Persistent conversation storage
- Automated IT ticket creation
- Enterprise authentication and access control
- Docker containerization
- Integration with enterprise IT service management platforms

## Author

**Sashwot Koirala**

[GitHub](https://github.com/sashwot)

## Application Demo

![AgenticHelpDesk CLI](screenshots/cli-demo.png)
