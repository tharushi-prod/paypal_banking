// File: frontend/js/api.js
const API_BASE = "http://localhost:9000/api";

async function api(path) {
  const res = await fetch(API_BASE + path, {
    headers: { "X-Role": document.getElementById("role").value, "X-Branch": document.getElementById("branch").value },
  });
  if (!res.ok) throw new Error((await res.json()).detail || res.statusText);
  return res.json();
}

function renderTable(rows) {
  if (!rows.length) return "<p>No records.</p>";
  const cols = Object.keys(rows[0]);
  return "<table><tr>" + cols.map(c => `<th>${c}</th>`).join("") + "</tr>" +
    rows.map(r => "<tr>" + cols.map(c => `<td>${r[c] ?? ""}</td>`).join("") + "</tr>").join("") + "</table>";
}

function showError(id, e) { document.getElementById(id).innerHTML = `<p class="error">${e.message}</p>`; }
