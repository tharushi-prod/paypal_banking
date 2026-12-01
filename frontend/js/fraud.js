// File: frontend/js/fraud.js
async function loadAlerts() {
  try {
    document.getElementById("fraud").innerHTML = renderTable(await api("/fraud/alerts?limit=8"));
  } catch (e) { showError("fraud", e); }
}
