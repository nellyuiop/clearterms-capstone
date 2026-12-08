# ClearTerms

ClearTerms is a multilingual legal-tech capstone application that helps non-lawyers understand contracts and digital agreements.

Users can paste agreement text or upload a machine-readable PDF/DOCX file in English, French, or Arabic. ClearTerms extracts and segments the agreement into traceable clauses, identifies common agreement topics, and links each finding to its supporting clause.

ClearTerms provides informational explanations only. It does not provide legal advice or legal judgments.

## Main features

- Paste agreement text for analysis
- Upload machine-readable PDF and DOCX files
- Support English, French, and Arabic
- Detect agreement language automatically
- Extract text from PDF and DOCX documents
- Segment agreements into clauses with stable IDs such as `CL-001`
- Track character positions for extracted clauses
- Analyze seven agreement categories:
  - Payments
  - Obligations
  - Deadlines
  - Automatic renewals
  - Cancellation
  - Data usage
  - Important restrictions
- Provide certainty states:
  - Confirmed
  - Not clearly stated
- Link findings to supporting clauses
- Expand supporting clause text in the interface
- Compare two pasted agreement versions
- Detect added, removed, and modified clauses
- Download or print analysis results
- Reset the active analysis
- Validate unsupported files, empty files, unreadable documents, unsupported languages, and oversized input

## Current limitations

- Scanned documents requiring OCR are not supported.
- Version comparison currently accepts two pasted text versions. Uploaded-file comparison is not implemented.
  -The current analyzer is deterministic and rule-based. It runs inside the ClearTerms backend using predefined multilingual signals and does not require an external AI API key.
- User accounts and saved agreement history are not implemented.
- The application does not provide legal advice.

## Architecture

ClearTerms uses a React frontend and a FastAPI backend.

```text
User
  |
  v
React/Vite frontend
  |
  | HTTP requests
  v
FastAPI backend
  |
  +-- Input validation
  +-- Language detection
  +-- PDF/DOCX extraction
  +-- Clause segmentation
  +-- Local agreement analysis
  +-- Version comparison
  +-- Response validation
```

## Technology stack

### Frontend

- React
- Vite
- JavaScript
- CSS

The frontend provides the upload, paste, comparison, analysis, evidence expansion, download, print, and reset workflows.

### Backend

- Python 3.11+
- FastAPI
- Pydantic
- Uvicorn
- PyMuPDF
- python-docx
- langdetect
- pytest
- Ruff

### Other components

- MongoDB configuration is included for future temporary data storage.
- The current text, upload, and comparison flows process data in memory and do not require a running MongoDB server.
- The current analysis provider is a local deterministic analyzer rather than an external AI service.

## Project structure

```text
ClearTerms_Project_Step2/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   ├── core/
│   │   ├── models/
│   │   └── services/
│   ├── tests/
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── docs/
├── .env.example
├── compose.yaml
└── README.md
```

## Prerequisites

Install the following:

- Python 3.11 or newer
- Node.js and npm
- Git

MongoDB is not required for the current analysis workflows.

## Backend setup

From the project root:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

On Windows:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

## Environment configuration

From the project root, create a local environment file:

```bash
cp .env.example .env
```

The main backend settings are:

```env
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=8000
FRONTEND_ORIGIN=http://localhost:5173

MONGODB_URI=mongodb://localhost:27017
MONGODB_DATABASE=clearterms
TEMPORARY_DATA_TTL_HOURS=24

MAX_UPLOAD_MB=10
MAX_DOCUMENT_PAGES=30

ANALYSIS_PROVIDER=mock
ANALYSIS_MODEL=
ANALYSIS_API_KEY=
```

No external AI API key is required for the current implementation.

For the frontend, create `frontend/.env` if needed:

```env
VITE_API_BASE_URL=http://localhost:8000/api
```

Do not commit real secrets or private credentials.

## Run the backend

From the backend directory:

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload
```

The backend will be available at:

`http://127.0.0.1:8000`

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

## Run the frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will normally be available at:

`http://localhost:5173`

## API endpoints

All API endpoints use the `/api` prefix.

### Health check

```http
GET /api/health
```

Returns the API status and version.

### Analyze pasted agreement text

```http
POST /api/agreements/text
```

Example request:

```json
{
  "text": "The customer must pay a monthly fee of 50 USD."
}
```

The response includes:

- Detected language
- Character count
- Clause count
- Segmented clauses
- Structured analysis
- Summary items
- Supporting clause IDs

### Upload a document

```http
POST /api/agreements/upload
```

The request must use `multipart/form-data` with a field named `file`.

Supported file types:

- PDF
- DOCX

The maximum file size is 10 MB.

Scanned documents without machine-readable text are rejected.

### Compare agreement versions

```http
POST /api/agreements/compare
```

Example request:

```json
{
  "original_text": "Original agreement version...",
  "revised_text": "Revised agreement version..."
}
```

The response identifies:

- Added clauses
- Removed clauses
- Modified clauses
- Original and revised clause text
- Counts for each change type

## Run backend tests

From the backend directory:

```bash
cd backend
source .venv/bin/activate
pytest
```

The test suite covers:

- Health checks
- Text submission
- Document upload
- Document extraction
- Language detection
- Clause segmentation
- Analysis validation
- Localized analysis
- Mock analysis
- Agreement comparison

Some third-party dependencies may produce deprecation warnings during testing. These warnings do not indicate failed tests.

## Build the frontend

From the frontend directory:

```bash
cd frontend
npm run build
```

To preview the production build locally:

```bash
npm run preview
```

## Development notes

ClearTerms currently uses a deterministic local analysis pipeline. The analyzer uses predefined multilingual signals for the supported agreement categories, produces schema-validated results, and links findings to extracted clauses.

This approach provides:

- Reproducible results
- Transparent evidence linking
- No external API cost
- No requirement to transmit agreement text to a third-party AI provider

The analysis provider interface is structured so that an external provider could be added in a future version without changing the main API structure.

## Disclaimer

ClearTerms provides informational agreement explanations only. It does not replace a qualified lawyer and does not provide legal advice.

## ## Live deployment

- Frontend: https://clearterms-frontend-ztfv.onrender.com
- Backend API: https://clearterms-api.onrender.com
- API documentation: https://clearterms-api.onrender.com/docs
