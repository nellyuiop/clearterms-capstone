# ClearTerms

ClearTerms is a capstone web application that helps non-lawyers understand contracts and digital agreements. It accepts machine-readable PDF or DOCX files, or pasted text, in English, French, or Arabic. It produces a structured explanation in the same language and links every confirmed finding to its supporting clause.

## Minimum viable product

The core flow is:

1. Upload a machine-readable agreement or paste its text.
2. Validate the input and detect English, French, or Arabic.
3. Extract and segment the text into traceable clauses.
4. Analyze seven categories: payments, obligations, deadlines, automatic renewals, cancellation rules, data usage, and important restrictions.
5. Display a standardized summary with certainty states and clause evidence.
6. Download or print the result and delete the active analysis.

The MVP does not include accounts, saved history, scanned-document OCR, general legal questions, or legal judgments. Version comparison is implemented only after the core workflow is stable.

## Technology stack

- Frontend: React with Vite
- Backend: Python with FastAPI
- Temporary data: MongoDB with automatic expiry
- Document parsing: PyMuPDF and python-docx
- Language detection: langdetect initially, verified against the three supported languages
- AI analysis: provider adapter with schema-validated output
- Testing: pytest for backend and Vitest for frontend

## Project structure

```text
clearterms-app/
  backend/       FastAPI application, parsers, analysis services, and tests
  frontend/      React interface
  docs/          Architecture, decisions, and API documentation
  .env.example   Safe configuration template
```

## Current milestone

Step 2 establishes the architecture and a minimal client/server scaffold. Contract analysis is not implemented yet. The first backend endpoint is `GET /api/health`, and the frontend identifies the current project status.

## Planned local setup

The dependency installation commands will be used when package access is available:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

```bash
cd frontend
npm install
npm run dev
```

Copy `.env.example` to `.env` before starting the services. Never commit real API keys.

