// File: frontend/js/customers.js
async function loadCustomer() {
  const id = document.getElementById("customer-id").value;
  try {
    const c = await api(`/customers/${id}`);
    document.getElementById("customer").innerHTML =
      `<h3>${c.first_name} ${c.last_name}</h3>
       <p>Mobile: ${c.mobile_no} &middot; Email: ${c.email}</p>
       <p>PAN: ${c.pan_no} &middot; Aadhaar: ${c.aadhaar_no}</p>
       <p>Date of birth: ${c.date_of_birth} &middot; ${c.city} ${c.pincode}</p>
       <p>Segment: ${c.customer_segment} &middot; KYC: ${c.kyc_status}</p>`;
    loadAccounts(id);
    loadLoans(id);
  } catch (e) { showError("customer", e); }
}
