const apiBaseUrl = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";


export async function getHealth() {
  const response = await fetch(`${apiBaseUrl}/health`, {
    headers: { Accept: "application/json" },
  });

  if (!response.ok) {
    throw new Error(`Health request failed with status ${response.status}`);
  }

  return response.json();
}

