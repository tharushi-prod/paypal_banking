// File: frontend/js/transactions.js
async function loadTransactions(accountId) {
  try {
    document.getElementById("transactions").innerHTML = renderTable(await api(`/accounts/${accountId}/transactions?limit=8`));
  } catch (e) { showError("transactions", e); }
}
