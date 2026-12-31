document.addEventListener('DOMContentLoaded', async () => {
      const firstName = document.getElementById('firstName');
      const lastName = document.getElementById('lastName');
      const phoneNumber = document.getElementById('phoneNumber');
      const licenseNumber = document.getElementById('licenseNumber');
      const form = document.getElementById('profileForm');
      const deleteAccountBtn = document.getElementById('deleteAccountBtn');

      // Load profile data
      try {
            const res = await fetch('/accounts/api/v1/profile/', { credentials: 'include' });
            if (res.ok) {
                  const data = await res.json();
                  firstName.value = data.first_name || '';
                  lastName.value = data.last_name || '';
                  phoneNumber.value = data.phone_number || '';
                  licenseNumber.value = data.license_number || '';
            }
      } catch (e) {
            console.error(e);
      }

      // Save profile
      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            const btn = form.querySelector('.btn-save');
            btn.textContent = 'در حال ذخیره...';

            try {
                  const res = await fetch('/accounts/api/v1/profile/', {
                  method: 'PUT',
                  headers: { 'Content-Type': 'application/json' },
                  credentials: 'include',
                  body: JSON.stringify({
                        first_name: firstName.value.trim(),
                        last_name: lastName.value.trim(),
                        license_number: licenseNumber.value.trim()
                  })
                  });

                  if (res.ok) {
                  btn.textContent = 'ذخیره شد ✓';
                  setTimeout(() => btn.textContent = 'ذخیره تغییرات', 2000);
                  } else {
                  btn.textContent = 'خطا در ذخیره';
                  setTimeout(() => btn.textContent = 'ذخیره تغییرات', 2000);
                  }
            } catch (e) {
                  btn.textContent = 'خطا در ارتباط';
                  setTimeout(() => btn.textContent = 'ذخیره تغییرات', 2000);
            }
      });

      if (deleteAccountBtn) {
            deleteAccountBtn.addEventListener('click', async () => {
                  if (!confirm('آیا از حذف حساب کاربری مطمئن هستید؟ این عمل قابل بازگشت نیست.')) return;

                  try {
                        const res = await fetch('/accounts/api/v1/delete-account/', {
                              method: 'DELETE',
                              credentials: 'include'
                        });

                        if (res.ok) {
                              window.location.href = '/accounts/login/';
                        } else {
                              alert('خطا در حذف حساب.');
                        }
                  } catch (e) {
                        alert('خطا در ارتباط با سرور.');
                  }
            });
      }
});