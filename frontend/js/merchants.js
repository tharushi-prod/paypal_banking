// File: frontend/js/merchants.js
async function loadMerchants() {
  try {
    const list = await api("/merchants");
    let html = renderTable(list);
    if (list.length) {
      const t = await api(`/merchants/${list[0].merchant_id}/terms`);
      html += `<h4>Terms for ${list[0].merchant_name}</h4><p>MDR ${t.mdr_rate_pct}% &middot; settlement ${t.settlement_days} days &middot; contract value ${t.contract_value}</p>`;
    }
    document.getElementById("merchants").innerHTML = html;
  } catch (e) { showError("merchants", e); }
}
