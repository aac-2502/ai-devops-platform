import http from "k6/http";

export default function () {

  const payload = JSON.stringify({
    prompt: "Explain DevOps in one sentence"
  });

  http.post(
    "http://localhost:8000/infer",
    payload,
    { headers: { "Content-Type": "application/json" } }
  );
}