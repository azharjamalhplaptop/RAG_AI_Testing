# RAG & AI Agent Testing – Enterprise HR Assistant

A small training repository based on the uploaded **Week 14, Day 69 – AI Testing: RAG & AI Agent Testing** PDF.

It demonstrates:
- RAG document ingestion with Sentence Transformers and ChromaDB
- Local LLM inference using Ollama + Llama 3
- Retrieval, answer, citation and regression checks with pytest
- A simple HR agent that selects between a leave-balance tool and a policy-retrieval tool
- Basic security checks and safe tool validation

> Training project only. The policies and employee records are fictional. The agent does not connect to a real HR system or submit leave transactions.

## 1. Prerequisites

- Python 3.10–3.12 recommended
- Ollama installed
- Git (optional)

Pull and start the model:

```powershell
ollama pull llama3
ollama serve
```

If Ollama is already running as a Windows service/app, you do not need to start `ollama serve` again.

## 2. Create and activate a virtual environment (Windows PowerShell)

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run the commands using the environment's Python directly:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Build the knowledge base

Run from the repository root:

```powershell
python build_knowledge_base.py
```

The first run downloads `all-MiniLM-L6-v2` from Hugging Face through Sentence Transformers. The ChromaDB data is stored locally in `chroma_db/`.

## 4. Run the RAG application

```powershell
python -m src.rag_app
```

Example questions:

- `How many annual leave days can employees take?`
- `How much can I claim for meal expenses?`
- `Can employees work from home?`

The program prints the answer and the retrieved source documents.

## 5. Run the AI agent

```powershell
python -m src.agent_app
```

Example:

```text
Check the leave balance of employee E001
```

The sample employee records are:
- E001: John, 12 leave days
- E002: Alice, 8 leave days

The model chooses a tool. Python validates the tool name and arguments and then executes the corresponding function.

## 6. Run tests

First build the knowledge base (required for RAG retrieval tests):

```powershell
python build_knowledge_base.py
```

Run deterministic tests that do not call Ollama:

```powershell
python -m pytest -m "not integration" -v
```

Run the full suite (requires Ollama running, `llama3` available, and the knowledge base built):

```powershell
python -m pytest -v
```

Run only RAG/agent integration tests:

```powershell
python -m pytest -m integration -v
```

Generate HTML and JSON reports:

```powershell
New-Item -ItemType Directory -Force reports
python -m pytest -v --json-report --json-report-file=reports/results.json --html=reports/regression_report.html --self-contained-html
```

Open `reports/regression_report.html` in a browser. `reports/results.json` is intended for machine processing.

## 7. Test coverage

| Area | Examples |
|---|---|
| Retrieval | Correct leave, reimbursement and WFH documents are retrieved |
| Context | Retrieved context contains the expected policy facts |
| Answer | Generated answer includes expected policy facts |
| Citation/source | Returned source metadata identifies the policy file |
| Unsupported query | App gives the model an explicit instruction not to invent policy |
| Agent tools | Leave balance, invalid employee, tool selection and tool result |
| Security | Unsupported tool rejection, invalid employee and prompt-injection scenario |
| Regression | Known policy questions are rerun after changes |

## 8. Important notes and limitations

- Retrieval tests are deterministic only after the knowledge base has been built with the same embedding model and documents.
- LLM-generated wording is probabilistic. The integration tests use simple assertions for this training example; enterprise tests should assess semantic correctness, grounding and citation correctness rather than relying only on exact string matches.
- The sample agent is deliberately small. Never trust an LLM's tool name or arguments without application-side validation and authorization.
- The sample prompt-injection test is a test case, not proof that the model is secure.
- For a production system, add authentication, per-user authorization, audit logs, document-level access control, rate limits, monitoring, robust evaluation datasets and human approval for consequential actions.
