const button = document.querySelector("#calculate");
const result = document.querySelector("#result");
button.addEventListener("click", async () => {
  const first = document.querySelector("#first").value;
  const second = document.querySelector("#second").value;
  const operator = document.querySelector("#operator").value;
  if (first === "" || second === "") { result.textContent = "Please enter both numbers."; return; }
  try {
    const response = await fetch("/api/calculate", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({first, second, operator}) });
    const data = await response.json();
    result.textContent = response.ok ? "Result: " + data.result : "Error: " + data.error;
  } catch { result.textContent = "Could not connect to the calculator server."; }
});
