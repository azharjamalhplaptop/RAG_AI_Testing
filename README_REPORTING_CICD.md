# Reporting, Evidence and CI/CD add-on

This add-on implements the reporting and CI/CD exercises from the Week 14, Day 69 PDF.

## Local execution (Windows PowerShell)

Run these commands from the `RAG_AI_Testing` project root with your virtual environment activated.

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Make sure Ollama is running and `llama3` is installed:

```powershell
ollama list
```

Build the RAG knowledge base:

```powershell
python build_knowledge_base.py
```

Run tests and create JSON + HTML reports:

```powershell
New-Item -ItemType Directory -Force reports
python -m pytest -v --json-report --json-report-file=reports/results.json --html=reports/regression_report.html --self-contained-html
```

Generate the AI-written QA summary:

```powershell
python generate_final_report.py
```

Generated files:

- `reports/results.json` – machine-readable pytest results
- `reports/regression_report.html` – browser-readable pytest report
- `reports/Final_AI_QA_Report.md` – Llama 3 summary of the JSON results
- `reports/evidence/` – screenshots for failed Playwright tests that use the `page` fixture

## Run only the deterministic tests

```powershell
python -m pytest -m "not integration" -v
```

## Run RAG and agent tests

```powershell
python -m pytest tests/test_rag.py -v
python -m pytest tests/test_agent.py -v
```

## Screenshot evidence

The `page` fixture in `conftest.py` is for browser-based Playwright tests. The current RAG and agent tests do not use a browser, so they will not create screenshots. If you add a UI test that accepts `page` as a fixture, a screenshot is saved if that test fails.

To watch the browser locally, set this before running the UI test:

```powershell
$env:PLAYWRIGHT_HEADLESS = "false"
```

## GitHub Actions

1. Push this project to a GitHub repository with a `main` branch.
2. Register a GitHub Actions **self-hosted runner** on a machine with Python, Git, Ollama, and the `llama3` model installed.
3. Ensure the runner service can access the local Ollama API at `http://localhost:11434`.
4. Push a commit or open a pull request against `main`, or manually run the workflow from the GitHub Actions tab.
5. Download the `AI-Testing-Reports` artifact from the workflow run.

The workflow uses `runs-on: self-hosted` because the local Ollama model is not automatically available on standard GitHub-hosted runners. Confirm that your runner's operating system and Python environment match the commands in the workflow.

## Important limitations

- Llama 3 summarises test results; it does not execute or independently verify the tests.
- Review the JSON and HTML reports as the source of truth. AI-generated explanations can be inaccurate.
- The screenshot fixture only applies to Playwright browser tests; terminal-based RAG tests need logs and structured assertions instead.
- This is a learning example, not a production-ready release gate.
