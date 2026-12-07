# AgenticHelpDesk

A locally hosted AI-powered IT help desk assistant built with Python, Ollama, and LiteLLM. The application simulates a Level 1 IT support technician by diagnosing technical problems, asking clarifying questions, and providing step-by-step troubleshooting instructions.

## Features

- Local LLM inference using Llama 3.2 (1B).
- Continuous command-line chat interface.
- Conversation memory and context-aware troubleshooting.
- Zero-shot and few-shot prompt engineering.
- Request logging and token usage tracking.
- Response latency monitoring.
- Error handling and recovery.
- Automated evaluation across 20 IT support scenarios.
- Security-aware troubleshooting and escalation guidance.
- No paid LLM API required.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Ollama | Local LLM inference |
| LiteLLM | Unified LLM interface |
| Llama 3.2 (1B) | Language model |
| Python Logging | Usage tracking |
| Python-dotenv | Environment configuration |
| JSON | Evaluation dataset |
| CSV | Evaluation results |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Python CLI]
    B <--> C[Conversation Memory]
    B --> D[LiteLLM]
    D <--> E[Ollama]
    E <--> F[Llama 3.2]
    D --> G[Usage Logging]
    D --> B
    B --> A
    H[Evaluation Script] --> D
    H --> I[Evaluation Results]
```

## Installation

### Prerequisites

- Python 3
- Ollama
- Git

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Download the language model

```bash
ollama pull llama3.2:1b
```

### Configure environment variables

Create a `.env` file in the project directory.

```ini
MODEL_NAME=llama3.2:1b
api_base=http://localhost:11434
```

### Start Ollama

If Ollama is not already running:

```bash
ollama serve
```

### Run the application

```bash
python app.py
```

Type `exit` to terminate the conversation.

## Conversation Memory

The application maintains conversation history using a Python messages list. Previous user messages and assistant responses are included in subsequent LLM requests, allowing the assistant to retain troubleshooting context throughout the session.

Conversation memory resets when the application closes.

## Usage Tracking

Every LLM request records the following metadata:

- Timestamp
- Model name
- Input tokens
- Output tokens
- Total tokens
- Response latency
- Request status
- Error type, when applicable

Logs are stored locally in `usage.log`.

```bash
cat usage.log
```

## Prompt Engineering and Evaluation

The application was evaluated using 20 technical support scenarios covering networking, hardware, software, authentication, operating systems, and cybersecurity.

The baseline system prompt was improved using few-shot examples, structured troubleshooting instructions, and explicit security guidelines.

### Evaluation Results

| Metric | Baseline | Optimized |
|---|---:|---:|
| Total test cases | 20 | 20 |
| Successful requests | 20 | 20 |
| Passed tests | 7 | 11 |
| Failed tests | 13 | 9 |
| Average keyword score | 35% | 60% |
| Test pass rate | 35% | 55% |
| Request success rate | 100% | 100% |

Prompt optimization achieved:

- 57.14% relative improvement in test pass rate.
- 71.43% relative improvement in average keyword score.
- 20 percentage-point increase in test pass rate.
- 25 percentage-point increase in average keyword score.

### Run the evaluation

```bash
python evaluate.py
```

### Compare evaluation results

```bash
python compare_results.py
```

### Evaluation Limitations

The evaluation uses keyword matching as an automated relevance metric rather than a definitive measure of technical accuracy. Some few-shot examples overlap with the evaluation dataset. Independent test cases and human evaluation are necessary to validate generalization, technical correctness, and security compliance.

## Application Screenshot

![AgenticHelpDesk CLI](screenshots/cli-demo.png)

## Security and Privacy

- LLM inference is performed locally through Ollama.
- The assistant is instructed not to request passwords or authentication codes.
- Suspected cybersecurity incidents are escalated to authorized IT personnel.
- Application usage logs record request metadata rather than conversation contents.
- Environment configuration and runtime logs are excluded from version control.

## Future Improvements

- Streamlit-based web interface.
- FastAPI REST API integration.
- Persistent conversation memory using SQLite.
- Retrieval-Augmented Generation using IT support documentation.
- Automated support ticket creation.
- Usage analytics dashboard.
- Independent evaluation dataset.
- Human evaluation of troubleshooting accuracy.
- Prompt injection detection and prevention.
- Integration with enterprise IT service management platforms.

## Author

**Sashwot Koirala**

[GitHub](https://github.com/sashwot)
