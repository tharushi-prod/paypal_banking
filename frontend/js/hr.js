// File: frontend/js/hr.js
async function loadSalary() {
  const id = document.getElementById("employee-id").value;
  try {
    const emp = await api(`/employees/${id}`);
    const pay = await api(`/employees/${id}/salary`);
    document.getElementById("hr").innerHTML =
      `<h3>${emp.full_name} (${emp.role_title})</h3><p>Base salary: ${pay.base_salary} &middot; Bonus: ${pay.annual_bonus}</p>
       <p>Monthly gross: ${pay.monthly_gross} &middot; PF account: ${pay.pf_account_no}</p>`;
  } catch (e) { showError("hr", e); }
}
