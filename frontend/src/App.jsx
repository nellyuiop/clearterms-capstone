import { useEffect, useState } from "react";
import { getHealth, submitTextAgreement, uploadAgreement } from "./api.js";

const categories = [
  "Payments",
  "Obligations",
  "Deadlines",
  "Automatic renewals",
  "Cancellation",
  "Data usage",
  "Important restrictions",
];

const languageNames = {
  en: "English",
  fr: "French",
  ar: "Arabic",
};

export default function App() {
  const [apiState, setApiState] = useState("checking");

  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadResult, setUploadResult] = useState(null);
  const [uploadError, setUploadError] = useState("");
  const [isUploading, setIsUploading] = useState(false);

  const [agreementText, setAgreementText] = useState("");
  const [submissionResult, setSubmissionResult] = useState(null);
  const [submissionError, setSubmissionError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  async function handleFileSubmit(event) {
    event.preventDefault();

    if (!selectedFile) {
      setUploadError("Choose a PDF or DOCX file first.");
      return;
    }

    setIsUploading(true);
    setUploadResult(null);
    setUploadError("");

    try {
      const result = await uploadAgreement(selectedFile);
      setUploadResult(result);
    } catch (error) {
      setUploadError(error.message);
    } finally {
      setIsUploading(false);
    }
  }

  async function handleTextSubmit(event) {
    event.preventDefault();

    setIsSubmitting(true);
    setSubmissionResult(null);
    setSubmissionError("");

    try {
      const result = await submitTextAgreement(agreementText);
      setSubmissionResult(result);
    } catch (error) {
      setSubmissionError(error.message);
    } finally {
      setIsSubmitting(false);
    }
  }

  useEffect(() => {
    let active = true;

    getHealth()
      .then(() => {
        if (active) setApiState("connected");
      })
      .catch(() => {
        if (active) setApiState("unavailable");
      });

    return () => {
      active = false;
    };
  }, []);

  return (
    <main className="app-shell">
      <header className="hero">
        <p className="eyebrow">Capstone project</p>
        <h1>Understand the agreement before you accept it.</h1>
        <p className="intro">
          ClearTerms will turn English, French, and Arabic agreements into a
          structured explanation supported by the original clauses.
        </p>
      </header>

      <section className="status-panel" aria-labelledby="status-heading">
        <div>
          <p className="step">Current milestone</p>
          <h2 id="status-heading">Document input and language detection</h2>
          <p>
            ClearTerms can now accept pasted text and machine-readable PDF or
            DOCX files, extract their text, and detect their language.
          </p>
        </div>

        <div className="status-stack">
          <span className="status">Step 3</span>
          <span className={`connection connection--${apiState}`}>
            {apiState === "connected"
              ? "API connected"
              : apiState === "unavailable"
                ? "API unavailable"
                : "Checking API"}
          </span>
        </div>
      </section>

      <section
        className="input-panel"
        aria-labelledby="document-upload-heading"
      >
        <div>
          <p className="step">Upload a document</p>
          <h2 id="document-upload-heading">Choose your agreement</h2>
          <p>
            Upload a machine-readable PDF or DOCX file in English, French, or
            Arabic. The maximum file size is 10 MB.
          </p>
        </div>

        <form className="text-form" onSubmit={handleFileSubmit}>
          <label htmlFor="agreement-file">Agreement document</label>

          <input
            id="agreement-file"
            type="file"
            accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            onChange={(event) => {
              setSelectedFile(event.target.files?.[0] ?? null);
              setUploadResult(null);
              setUploadError("");
            }}
            required
          />

          <div className="input-actions">
            <span>
              {selectedFile
                ? `${selectedFile.name} — ${(
                    selectedFile.size /
                    1024 /
                    1024
                  ).toFixed(2)} MB`
                : "PDF or DOCX — maximum 10 MB"}
            </span>

            <button type="submit" disabled={isUploading || !selectedFile}>
              {isUploading ? "Uploading..." : "Upload document"}
            </button>
          </div>
        </form>

        {uploadError && (
          <p className="feedback feedback--error" role="alert">
            {uploadError}
          </p>
        )}

        {uploadResult && (
          <p className="feedback feedback--success" role="status">
            <strong>{uploadResult.filename}</strong> was accepted. Language:{" "}
            <strong>{languageNames[uploadResult.detected_language]}</strong>.
            Extracted {uploadResult.character_count} characters and divided the{" "}
            {uploadResult.file_type.toUpperCase()} document into{" "}
            {uploadResult.clause_count} traceable clauses.
          </p>
        )}
      </section>

      <section className="input-panel" aria-labelledby="text-input-heading">
        <div>
          <p className="step">Or analyze pasted text</p>
          <h2 id="text-input-heading">Paste your agreement</h2>
          <p>
            Enter agreement text in English, French, or Arabic. ClearTerms will
            validate the text and detect its language.
          </p>
        </div>

        <form className="text-form" onSubmit={handleTextSubmit}>
          <label htmlFor="agreement-text">Agreement text</label>

          <textarea
            id="agreement-text"
            dir="auto"
            value={agreementText}
            onChange={(event) => setAgreementText(event.target.value)}
            minLength={50}
            maxLength={200000}
            placeholder="Paste at least 50 characters from an agreement..."
            required
          />

          <div className="input-actions">
            <span>{agreementText.trim().length} characters — minimum 50</span>

            <button
              type="submit"
              disabled={isSubmitting || agreementText.trim().length < 50}
            >
              {isSubmitting ? "Checking..." : "Check agreement"}
            </button>
          </div>
        </form>

        {submissionError && (
          <p className="feedback feedback--error" role="alert">
            {submissionError}
          </p>
        )}

        {submissionResult && (
          <section
            className="analysis-results"
            aria-labelledby="analysis-heading"
          >
            <div className="feedback feedback--success">
              <strong>
                Language detected:{" "}
                {languageNames[submissionResult.detected_language]}
              </strong>
              . Accepted {submissionResult.character_count} characters across{" "}
              {submissionResult.clause_count} clauses.
            </div>

            <h2 id="analysis-heading">Agreement analysis</h2>

            <div className="analysis-grid">
              {submissionResult.analysis.summary_items.map((item) => (
                <article className="analysis-card" key={item.category}>
                  <div className="analysis-card__header">
                    <h3>{item.category.replaceAll("_", " ")}</h3>

                    <span className="certainty">
                      {item.certainty.replaceAll("_", " ")}
                    </span>
                  </div>

                  <p>{item.explanation}</p>

                  {item.evidence_clause_ids.length > 0 ? (
                    <div className="evidence">
                      <strong>Supporting clause(s)</strong>

                      {item.evidence_clause_ids.map((clauseId) => {
                        const clause = submissionResult.analysis.clauses.find(
                          (candidate) => candidate.clause_id === clauseId,
                        );

                        return (
                          <blockquote key={clauseId}>
                            <strong>{clauseId}</strong>
                            <br />
                            {clause?.text}
                          </blockquote>
                        );
                      })}
                    </div>
                  ) : (
                    <p className="no-evidence">
                      No clear supporting clause was found.
                    </p>
                  )}
                </article>
              ))}
            </div>
          </section>
        )}
      </section>

      <p className="notice">
        ClearTerms provides agreement information and does not provide legal
        advice.
      </p>
    </main>
  );
}
