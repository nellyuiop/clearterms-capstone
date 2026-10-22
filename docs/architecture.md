# ClearTerms Architecture

## Architectural goal

The architecture keeps document processing and AI analysis on the server, where files, prompts, schema validation, and secrets can be controlled. The React client only manages user interaction and displays validated results.

```mermaid
flowchart TD
    U[User] --> F[React client]
    F --> A[FastAPI service]
    A --> P[Document pipeline]
    P --> L[Language and clause processing]
    L --> M[AI provider adapter]
    M --> V[Schema and evidence validator]
    V --> A
    A <--> D[(MongoDB temporary records)]
```

## Components

### React client

The client will provide document upload, pasted-text input, progress feedback, the standardized explanation, clause navigation, download, deletion, and later version comparison. Arabic screens and results will use right-to-left presentation.

### FastAPI service

The API owns input validation, file parsing, language detection, clause identifiers, AI orchestration, output validation, deletion, and report generation. The client never communicates directly with the AI provider or database.

### Document pipeline

PDF text will be extracted with PyMuPDF and DOCX text with python-docx. The pipeline will preserve available page, paragraph, heading, and section information before assigning stable clause identifiers.

### AI provider adapter

Analysis will be accessed through an internal provider interface. This prevents the rest of the project from depending on one vendor and allows a mock implementation for early development and automated tests.

### MongoDB temporary storage

MongoDB will hold temporary analysis status, clause records, validated results, and expiry timestamps. A TTL index will remove abandoned records automatically. Uploaded files will remain temporary and will not be stored as permanent user history in the MVP.

## Initial API boundary

| Method | Route | Purpose | Milestone |
|---|---|---|---|
| GET | `/api/health` | Confirm that the backend is available | Step 2 |
| POST | `/api/agreements/analyze-file` | Upload and begin analysis | Step 3 |
| POST | `/api/agreements/analyze-text` | Submit pasted text | Step 3 |
| GET | `/api/analyses/{analysis_id}` | Read processing status or validated results | Step 4 |
| DELETE | `/api/analyses/{analysis_id}` | Delete the active analysis | Step 5 |
| GET | `/api/analyses/{analysis_id}/report` | Download the explanation | Step 5 |
| POST | `/api/comparisons` | Compare two agreement versions | Stretch milestone |

## Temporary analysis record

An analysis record will contain:

- a server-generated analysis identifier;
- processing status and safe error information;
- input type, original filename, page count, and primary language;
- ordered clauses with source locations;
- validated summary items with category, explanation, certainty, and evidence identifiers;
- creation and automatic-expiry timestamps.

## Security boundaries

- Files are validated by content and extension before parsing.
- API keys remain in server-side environment variables.
- Raw agreement text is excluded from ordinary logs.
- Model output is schema-validated and rendered as text.
- Instructions found inside agreements are treated as document content, not system commands.
- The user can delete the active analysis, and abandoned records expire automatically.

