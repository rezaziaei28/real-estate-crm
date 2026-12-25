document.addEventListener('DOMContentLoaded', () => {
      const form = document.getElementById('visitForm');
      const errorText = document.getElementById('formError');
      const editId = new URLSearchParams(window.location.search).get('edit');
      const deleteBtn = document.getElementById('deleteVisitBtn');

      function showError(message) {
            errorText.textContent = message;
            errorText.classList.add('show');
      }

      function clearError() {
            errorText.textContent = '';
            errorText.classList.remove('show');
      }

      // --- Load customers and properties for dropdowns ---
      async function loadOptions() {
            try {
                  const customersRes = await fetch('/customers/api/v1/', { credentials: 'include' });
                  if (customersRes.ok) {
                  const data = await customersRes.json();
                  const items = Array.isArray(data) ? data : data.results || [];
                  const select = document.getElementById('customerId');
                  items.forEach(c => {
                        const option = document.createElement('option');
                        option.value = c.id;
                        option.textContent = `${c.first_name} ${c.last_name}`;
                        select.appendChild(option);
                  });
                  }

                  const propertiesRes = await fetch('/api/v1/', { credentials: 'include' });
                  if (propertiesRes.ok) {
                  const data = await propertiesRes.json();
                  const items = Array.isArray(data) ? data : data.results || [];
                  const select = document.getElementById('propertyId');
                  items.forEach(p => {
                        const option = document.createElement('option');
                        option.value = p.id;
                        option.textContent = p.title;
                        select.appendChild(option);
                  });
                  }
            } catch (e) { console.error(e); }
      }

      // --- Load visit data (edit mode) ---
      async function loadVisitData() {
            if (!editId) return;
            try {
                  const res = await fetch(`/visits/api/v1/${editId}/`, { credentials: 'include' });
                  if (res.ok) {
                  const v = await res.json();
                  document.getElementById('customerId').value = v.customer;
                  document.getElementById('propertyId').value = v.property;
                  document.getElementById('visitDate').value = v.visit_date;
                  document.getElementById('visitTime').value = v.visit_time;
                  document.getElementById('status').value = v.status;
                  document.getElementById('notes').value = v.notes || '';
                  }
            } catch (e) { console.error(e); }
      }

      // --- Delete ---
      if (deleteBtn && editId) {
            deleteBtn.addEventListener('click', async () => {
                  if (!confirm('آیا از حذف این بازدید مطمئن هستید؟')) return;
                  try {
                  const res = await fetch(`/visits/api/v1/${editId}/`, {
                        method: 'DELETE',
                        credentials: 'include'
                  });
                  if (res.ok) {
                        window.location.href = '/visits/';
                  } else {
                        alert('خطا در حذف بازدید.');
                  }
                  } catch (e) { console.error(e); }
            });
      }

      // --- Submit ---
      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            clearError();

            const customerId = document.getElementById('customerId').value;
            const propertyId = document.getElementById('propertyId').value;
            const visitDate = document.getElementById('visitDate').value;
            const visitTime = document.getElementById('visitTime').value;

            if (!customerId) {
                  showError('انتخاب مشتری الزامی است.');
                  return;
            }
            if (!propertyId) {
                  showError('انتخاب ملک الزامی است.');
                  return;
            }
            if (!visitDate) {
                  showError('تاریخ بازدید الزامی است.');
                  return;
            }
            if (!visitTime) {
                  showError('ساعت بازدید الزامی است.');
                  return;
            }

            const data = {
                  customer: parseInt(customerId),
                  property: parseInt(propertyId),
                  visit_date: visitDate,
                  visit_time: visitTime,
                  status: document.getElementById('status').value,
                  notes: document.getElementById('notes').value.trim(),
            };

            const submitBtn = form.querySelector('button[type="submit"]');
            submitBtn.textContent = 'در حال ثبت...';
            submitBtn.disabled = true;

            try {
                  const url = editId ? `/visits/api/v1/${editId}/` : '/visits/api/v1/';
                  const method = editId ? 'PUT' : 'POST';
                  const res = await fetch(url, {
                  method: method,
                  headers: { 'Content-Type': 'application/json' },
                  credentials: 'include',
                  body: JSON.stringify(data)
                  });

                  if (res.ok) {
                  window.location.href = '/visits/';
                  } else {
                  showError('خطا در ثبت بازدید.');
                  submitBtn.textContent = 'ثبت بازدید';
                  submitBtn.disabled = false;
                  }
            } catch (err) {
                  showError('خطا در ارتباط با سرور.');
                  submitBtn.textContent = 'ثبت بازدید';
                  submitBtn.disabled = false;
            }
      });

      // Initialize
      loadOptions();
      loadVisitData();
});