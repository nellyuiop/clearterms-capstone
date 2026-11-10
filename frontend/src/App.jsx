import { useEffect, useState } from "react";
import { getHealth, submitTextAgreement } from "./api.js";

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
  const [agreementText, setAgreementText] = useState("");
  const [submissionResult, setSubmissionResult] = useState(null);
  const [submissionError, setSubmissionError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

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
          <h2 id="status-heading">Architecture and project setup</h2>
          <p>
            The client and API foundations are ready. Document upload and
            analysis are implemented in the next milestones.
          </p>
        </div>
        <div className="status-stack">
          <span className="status">Step 2</span>
          <span className={`connection connection--${apiState}`}>
            {apiState === "connected"
              ? "API connected"
              : apiState === "unavailable"
                ? "API unavailable"
                : "Checking API"}
          </span>
        </div>
      </section>
      <section className="input-panel" aria-labelledby="text-input-heading">
        <div>
          <p className="step">Analyze pasted text</p>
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
          <p className="feedback feedback--success" role="status">
            Language detected:{" "}
            <strong>{languageNames[submissionResult.detected_language]}</strong>
            . Accepted {submissionResult.character_count} characters.
          </p>
        )}
      </section>
      <section aria-labelledby="categories-heading">
        <h2 id="categories-heading">Planned agreement summary</h2>
        <div className="category-grid">
          {categories.map((category) => (
            <article className="category-card" key={category}>
              <span aria-hidden="true">✓</span>
              <h3>{category}</h3>
            </article>
          ))}
        </div>
      </section>

      <p className="notice">
        ClearTerms provides agreement information and does not provide legal
        advice.
      </p>
    </main>
  );
}
