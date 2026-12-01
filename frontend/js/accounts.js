// File: frontend/js/accounts.js
async function loadAccounts(customerId) {
  try {
    const accounts = await api(`/customers/${customerId}/accounts`);
    let html = renderTable(accounts);
    for (const a of accounts) {
      const cards = await api(`/accounts/${a.account_id}/cards`);
      html += `<h4>Cards on ${a.account_no}</h4>` + renderTable(cards);    // card_number arrives as last four digits
      loadTransactions(a.account_id);
    }
    document.getElementById("accounts").innerHTML = html;
  } catch (e) { showError("accounts", e); }
}
