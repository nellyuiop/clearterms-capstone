import { useEffect, useState } from "react";

import { getHealth } from "./api.js";


const categories = [
  "Payments",
  "Obligations",
  "Deadlines",
  "Automatic renewals",
  "Cancellation",
  "Data usage",
  "Important restrictions",
];


export default function App() {
  const [apiState, setApiState] = useState("checking");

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
          ClearTerms will turn English, French, and Arabic agreements into a structured explanation
          supported by the original clauses.
        </p>
      </header>

      <section className="status-panel" aria-labelledby="status-heading">
        <div>
          <p className="step">Current milestone</p>
          <h2 id="status-heading">Architecture and project setup</h2>
          <p>
            The client and API foundations are ready. Document upload and analysis are implemented
            in the next milestones.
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
        ClearTerms provides agreement information and does not provide legal advice.
      </p>
    </main>
  );
}

