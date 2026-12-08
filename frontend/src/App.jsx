import { useEffect, useRef, useState } from "react";
import {
  compareAgreements,
  getHealth,
  submitTextAgreement,
  uploadAgreement,
} from "./api.js";
const languageNames = { en: "English", fr: "French", ar: "Arabic" };

const categoryLabels = {
  payments: "Payments",
  obligations: "Obligations",
  deadlines: "Deadlines",
  automatic_renewals: "Automatic renewals",
  cancellation: "Cancellation",
  data_usage: "Data usage",
  restrictions: "Important restrictions",
};

function labelFor(value) {
  return categoryLabels[value] ?? value.replaceAll("_", " ");
}

function Evidence({ item, clauses }) {
  if (!item.evidence_clause_ids?.length) {
    return <p className="no-evidence">No clear supporting clause was found.</p>;
  }

  return (
    <div className="evidence-list">
      {item.evidence_clause_ids.map((clauseId) => {
        const clause = clauses.find(
          (candidate) => candidate.clause_id === clauseId,
        );
        return (
          <details className="evidence-item" key={clauseId}>
            <summary>
              <span className="clause-id">{clauseId}</span>
              <span>View supporting clause</span>
            </summary>
            <p>{clause?.text ?? "Clause text unavailable."}</p>
          </details>
        );
      })}
    </div>
  );
}

function AnalysisResults({
  result,
  sourceLabel,
  onDownload,
  onPrint,
  onReset,
}) {
  const analysis = result?.analysis;
  if (!analysis) return null;

  const confirmedCount = analysis.summary_items.filter(
    (item) => item.certainty === "confirmed",
  ).length;

  return (
    <section className="results-section" aria-labelledby="results-heading">
      <div className="results-heading-row">
        <div>
          <p className="section-kicker">Analysis complete</p>
          <h2 id="results-heading">Agreement overview</h2>
          <p className="section-description">
            ClearTerms organized the agreement into traceable topics. Open a
            topic to inspect the exact clause behind it.
          </p>
        </div>
        <div className="results-actions">
          <button type="button" onClick={onDownload}>
            Download
          </button>

          <button type="button" onClick={onPrint}>
            Print
          </button>

          <button type="button" className="secondary-action" onClick={onReset}>
            Start over
          </button>
        </div>
      </div>

      <div className="overview-grid">
        <div className="overview-stat">
          <span>Source</span>
          <strong>{sourceLabel}</strong>
        </div>
        <div className="overview-stat">
          <span>Language</span>
          <strong>
            {languageNames[analysis.language] ?? analysis.language}
          </strong>
        </div>
        <div className="overview-stat">
          <span>Clauses</span>
          <strong>{analysis.clauses.length}</strong>
        </div>
        <div className="overview-stat">
          <span>Topics identified</span>
          <strong>{confirmedCount}</strong>
        </div>
      </div>

      <div className="topic-list">
        {analysis.summary_items.map((item) => (
          <article className="topic-card" key={item.category}>
            <div className="topic-card-header">
              <div className="topic-title-wrap">
                <span
                  className={`topic-indicator topic-indicator--${item.certainty}`}
                  aria-hidden="true"
                />
                <h3>{labelFor(item.category)}</h3>
              </div>
              <span className={`certainty certainty--${item.certainty}`}>
                {labelFor(item.certainty)}
              </span>
            </div>

            <p className="topic-explanation">{item.explanation}</p>
            <Evidence item={item} clauses={analysis.clauses} />
          </article>
        ))}
      </div>
    </section>
  );
}

export default function App() {
  const fileInputRef = useRef(null);
  const [apiState, setApiState] = useState("checking");
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadResult, setUploadResult] = useState(null);
  const [uploadError, setUploadError] = useState("");
  const [isUploading, setIsUploading] = useState(false);
  const [agreementText, setAgreementText] = useState("");
  const [submissionResult, setSubmissionResult] = useState(null);
  const [submissionError, setSubmissionError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [originalVersion, setOriginalVersion] = useState("");
  const [revisedVersion, setRevisedVersion] = useState("");
  const [comparisonResult, setComparisonResult] = useState(null);
  const [comparisonError, setComparisonError] = useState("");
  const [isComparing, setIsComparing] = useState(false);
  useEffect(() => {
    let active = true;
    getHealth()
      .then(() => active && setApiState("connected"))
      .catch(() => active && setApiState("unavailable"));
    return () => {
      active = false;
    };
  }, []);

  function chooseFile(file) {
    if (!file) return;
    setSelectedFile(file);
    setUploadResult(null);
    setUploadError("");
  }

  function handleDrop(event) {
    event.preventDefault();
    chooseFile(event.dataTransfer.files?.[0]);
  }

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
      setUploadResult(await uploadAgreement(selectedFile));
    } catch (error) {
      setUploadError(error.message || "The document could not be uploaded.");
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
      setSubmissionResult(await submitTextAgreement(agreementText));
    } catch (error) {
      setSubmissionError(
        error.message || "The agreement could not be analyzed.",
      );
    } finally {
      setIsSubmitting(false);
    }
  }
  async function handleCompareSubmit(event) {
    event.preventDefault();

    setIsComparing(true);
    setComparisonResult(null);
    setComparisonError("");

    try {
      const result = await compareAgreements(originalVersion, revisedVersion);

      setComparisonResult(result);
    } catch (error) {
      setComparisonError(
        error.message || "The agreement versions could not be compared.",
      );
    } finally {
      setIsComparing(false);
    }
  }
  function getActiveResult() {
    return submissionResult ?? uploadResult;
  }

  function downloadAnalysis() {
    const result = getActiveResult();
    const analysis = result?.analysis;

    if (!analysis) return;

    const content = [
      "ClearTerms Agreement Explanation",
      "",
      `Language: ${languageNames[analysis.language] ?? analysis.language}`,
      `Clauses analyzed: ${analysis.clauses.length}`,
      "",
      "TOPIC FINDINGS",
      "",
      ...analysis.summary_items.flatMap((item) => [
        labelFor(item.category),
        `Status: ${labelFor(item.certainty)}`,
        item.explanation,
        `Supporting clauses: ${
          item.evidence_clause_ids.length
            ? item.evidence_clause_ids.join(", ")
            : "No clear supporting clause"
        }`,
        "",
      ]),
    ].join("\n");

    const blob = new Blob([content], {
      type: "text/plain;charset=utf-8",
    });

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;
    link.download = "clearterms-explanation.txt";
    link.click();

    URL.revokeObjectURL(url);
  }

  function printAnalysis() {
    window.print();
  }

  function resetAnalysis() {
    setSelectedFile(null);
    setUploadResult(null);
    setUploadError("");
    setAgreementText("");
    setSubmissionResult(null);
    setSubmissionError("");

    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  }
  const activeResult = submissionResult ?? uploadResult;
  const sourceLabel = submissionResult
    ? "Pasted text"
    : (uploadResult?.filename ?? "Uploaded document");

  return (
    <main className="app-shell">
      <header className="site-header">
        <a className="brand" href="/" aria-label="ClearTerms home">
          <span className="brand-mark">C</span>
          <span>ClearTerms</span>
        </a>
        <span className={`api-status api-status--${apiState}`}>
          <span aria-hidden="true" />
          {apiState === "connected"
            ? "Ready"
            : apiState === "unavailable"
              ? "Offline"
              : "Connecting"}
        </span>
      </header>

      <section className="hero">
        <h1>Understand what you are agreeing to.</h1>
        <p className="intro">
          Upload a document or paste its text. ClearTerms highlights the topics
          that matter and connects every explanation to the original clause.
        </p>
      </section>

      <section className="workspace" aria-labelledby="workspace-heading">
        <div className="workspace-heading">
          <div>
            <p className="section-kicker">Start an analysis</p>
            <h2 id="workspace-heading">Choose how to provide your agreement</h2>
          </div>
          <p>English, French, and Arabic · PDF or DOCX · maximum 10 MB</p>
        </div>

        <div className="input-grid">
          <form
            className="input-card input-card--primary"
            onSubmit={handleFileSubmit}
          >
            <div className="input-card-heading">
              <span className="input-icon" aria-hidden="true">
                ↑
              </span>
              <div>
                <h3>Upload a document</h3>
                <p>Best for a complete agreement file.</p>
              </div>
            </div>
            <button
              className="dropzone"
              type="button"
              onClick={() => fileInputRef.current?.click()}
              onDragOver={(event) => event.preventDefault()}
              onDrop={handleDrop}
            >
              <span className="dropzone-title">
                {selectedFile
                  ? selectedFile.name
                  : "Drop your PDF or DOCX here"}
              </span>
              <span className="dropzone-hint">
                {selectedFile
                  ? `${(selectedFile.size / 1024 / 1024).toFixed(2)} MB · Ready to upload`
                  : "or click to browse your files"}
              </span>
            </button>
            <input
              ref={fileInputRef}
              className="visually-hidden"
              id="agreement-file"
              type="file"
              accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document"
              onChange={(event) => chooseFile(event.target.files?.[0])}
            />
            <button
              className="primary-button"
              type="submit"
              disabled={isUploading || !selectedFile}
            >
              {isUploading ? "Analyzing document…" : "Analyze document"}
            </button>
            {uploadError && (
              <p className="feedback feedback--error" role="alert">
                {uploadError}
              </p>
            )}
            {uploadResult && !uploadResult.analysis && (
              <p className="feedback feedback--success" role="status">
                <strong>{uploadResult.filename}</strong> was accepted and its
                text was extracted.
              </p>
            )}
          </form>

          <form className="input-card" onSubmit={handleTextSubmit}>
            <div className="input-card-heading">
              <span className="input-icon" aria-hidden="true">
                ✎
              </span>
              <div>
                <h3>Paste agreement text</h3>
                <p>Useful for a clause or excerpt.</p>
              </div>
            </div>
            <textarea
              id="agreement-text"
              dir="auto"
              value={agreementText}
              onChange={(event) => setAgreementText(event.target.value)}
              minLength={50}
              maxLength={400000}
              placeholder="Paste at least 50 characters…"
              required
            />
            <div className="input-footer">
              <span>{agreementText.trim().length} / 50 minimum characters</span>
              <button
                className="primary-button"
                type="submit"
                disabled={isSubmitting || agreementText.trim().length < 50}
              >
                {isSubmitting ? "Analyzing…" : "Analyze text"}
              </button>
            </div>
            {submissionError && (
              <p className="feedback feedback--error" role="alert">
                {submissionError}
              </p>
            )}
          </form>
        </div>
      </section>
      <section
        className="comparison-section"
        aria-labelledby="comparison-heading"
      >
        <div className="section-heading">
          <p className="section-kicker">Compare versions</p>
          <h2 id="comparison-heading">See what changed</h2>
          <p className="section-description">
            Paste two versions of an agreement to identify added, removed, and
            modified clauses.
          </p>
        </div>

        <form className="comparison-form" onSubmit={handleCompareSubmit}>
          <div className="comparison-inputs">
            <label>
              Original version
              <textarea
                value={originalVersion}
                onChange={(event) => setOriginalVersion(event.target.value)}
                minLength={50}
                maxLength={400000}
                placeholder="Paste the original agreement version…"
                required
              />
            </label>

            <label>
              Revised version
              <textarea
                value={revisedVersion}
                onChange={(event) => setRevisedVersion(event.target.value)}
                minLength={50}
                maxLength={400000}
                placeholder="Paste the revised agreement version…"
                required
              />
            </label>
          </div>

          <button
            className="primary-button"
            type="submit"
            disabled={
              isComparing ||
              originalVersion.trim().length < 50 ||
              revisedVersion.trim().length < 50
            }
          >
            {isComparing ? "Comparing…" : "Compare versions"}
          </button>
        </form>

        {comparisonError && (
          <p className="feedback feedback--error" role="alert">
            {comparisonError}
          </p>
        )}

        {comparisonResult && (
          <div className="comparison-results">
            <div className="comparison-summary">
              <strong>{comparisonResult.modified_count} modified</strong>
              <strong>{comparisonResult.added_count} added</strong>
              <strong>{comparisonResult.removed_count} removed</strong>
            </div>

            {comparisonResult.changes.map((change, index) => (
              <article
                className="change-card"
                key={`${change.change_type}-${index}`}
              >
                <span
                  className={`change-badge change-badge--${change.change_type}`}
                >
                  {change.change_type}
                </span>

                {change.old_clause && (
                  <div>
                    <strong>Original</strong>
                    <p>{change.old_clause.text}</p>
                  </div>
                )}

                {change.new_clause && (
                  <div>
                    <strong>Revised</strong>
                    <p>{change.new_clause.text}</p>
                  </div>
                )}
              </article>
            ))}
          </div>
        )}
      </section>
      {activeResult?.analysis && (
        <AnalysisResults
          result={activeResult}
          sourceLabel={sourceLabel}
          onDownload={downloadAnalysis}
          onPrint={printAnalysis}
          onReset={resetAnalysis}
        />
      )}
      <p className="notice">
        ClearTerms explains agreement content for information only. It does not
        provide legal advice.
      </p>
    </main>
  );
}
