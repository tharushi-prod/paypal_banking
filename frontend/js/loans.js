// File: frontend/js/loans.js
async function loadLoans(customerId) {
  try {
    document.getElementById("loans").innerHTML = renderTable(await api(`/customers/${customerId}/loans`));
  } catch (e) { showError("loans", e); }
}
