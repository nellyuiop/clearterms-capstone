const apiBaseUrl =
  import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";

export async function getHealth() {
  const response = await fetch(`${apiBaseUrl}/health`, {
    headers: { Accept: "application/json" },
  });

  if (!response.ok) {
    throw new Error(`Health request failed with status ${response.status}`);
  }

  return response.json();
}

export async function submitTextAgreement(text) {
  const response = await fetch(`${apiBaseUrl}/agreements/text`, {
    method: "POST",
    headers: {
      Accept: "application/json",
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ text }),
  });

  const data = await response.json();

  if (!response.ok) {
    const message =
      typeof data.detail === "string"
        ? data.detail
        : "The agreement text could not be submitted.";

    throw new Error(message);
  }

  return data;
}
export async function uploadAgreement(file) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${apiBaseUrl}/agreements/upload`, {
    method: "POST",
    headers: {
      Accept: "application/json",
    },
    body: formData,
  });

  const data = await response.json();

  if (!response.ok) {
    const message =
      typeof data.detail === "string"
        ? data.detail
        : "The document could not be uploaded.";

    throw new Error(message);
  }

  return data;
}
export async function compareAgreements(originalText, revisedText) {
  const response = await fetch(`${apiBaseUrl}/agreements/compare`, {
    method: "POST",
    headers: {
      Accept: "application/json",
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      original_text: originalText,
      revised_text: revisedText,
    }),
  });

  const data = await response.json();

  if (!response.ok) {
    const message =
      typeof data.detail === "string"
        ? data.detail
        : "The agreement versions could not be compared.";

    throw new Error(message);
  }

  return data;
}
