document.addEventListener('DOMContentLoaded', () => {
      const form = document.getElementById('customerForm');
      const errorText = document.getElementById('formError');
      const editId = new URLSearchParams(window.location.search).get('edit');
      const deleteBtn = document.getElementById('deleteCustomerBtn');

      function showError(message) {
            errorText.textContent = message;
            errorText.classList.add('show');
      }

      function clearError() {
            errorText.textContent = '';
            errorText.classList.remove('show');
      }

      if (editId) {
            fetch(`/customers/api/v1/${editId}/`, { credentials: 'include' })
                  .then(res => res.ok ? res.json() : null)
                  .then(c => {
                  if (c) {
                        document.getElementById('firstName').value = c.first_name;
                        document.getElementById('lastName').value = c.last_name;
                        document.getElementById('phoneNumber').value = c.phone_number;
                        document.getElementById('customerType').value = c.customer_type;
                        document.getElementById('budget').value = c.budget || '';
                        document.getElementById('preferredArea').value = c.preferred_area || '';
                        document.getElementById('status').value = c.status;
                  }
                  })
                  .catch(e => console.error(e));
      }

      if (deleteBtn && editId) {
            deleteBtn.addEventListener('click', async () => {
                  if (!confirm('آیا از حذف این مشتری مطمئن هستید؟')) return;
                  try {
                  const res = await fetch(`/customers/api/v1/${editId}/`, {
                        method: 'DELETE',
                        credentials: 'include'
                  });
                  if (res.ok) {
                        window.location.href = '/customers/';
                  } else {
                        alert('خطا در حذف مشتری.');
                  }
                  } catch (e) { console.error(e); }
            });
      }

      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            clearError();

            const firstName = document.getElementById('firstName').value.trim();
            const lastName = document.getElementById('lastName').value.trim();
            const phoneNumber = document.getElementById('phoneNumber').value.trim();

            if (!firstName || !lastName) {
                  showError('نام و نام خانوادگی الزامی است.');
                  return;
            }
            if (!/^09\d{9}$/.test(phoneNumber)) {
                  showError('شماره موبایل معتبر نیست.');
                  return;
            }

            const data = {
                  first_name: firstName,
                  last_name: lastName,
                  phone_number: phoneNumber,
                  customer_type: document.getElementById('customerType').value,
                  budget: document.getElementById('budget').value.trim(),
                  preferred_area: document.getElementById('preferredArea').value.trim(),
                  status: document.getElementById('status').value,
            };

            const submitBtn = form.querySelector('button[type="submit"]');
            submitBtn.textContent = 'در حال ثبت...';
            submitBtn.disabled = true;

            try {
                  const url = editId ? `/customers/api/v1/${editId}/` : '/customers/api/v1/';
                  const method = editId ? 'PUT' : 'POST';
                  const res = await fetch(url, {
                  method: method,
                  headers: { 'Content-Type': 'application/json' },
                  credentials: 'include',
                  body: JSON.stringify(data)
                  });

                  if (res.ok) {
                  window.location.href = '/customers/';
                  } else {
                  showError('خطا در ثبت مشتری.');
                  submitBtn.textContent = 'ثبت مشتری';
                  submitBtn.disabled = false;
                  }
            } catch (err) {
                  showError('خطا در ارتباط با سرور.');
                  submitBtn.textContent = 'ثبت مشتری';
                  submitBtn.disabled = false;
            }
      });
});