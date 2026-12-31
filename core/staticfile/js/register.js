document.addEventListener('DOMContentLoaded', () => {
      const form = document.getElementById('registerForm');
      const errorText = document.getElementById('authError');
      const submitBtn = document.getElementById('authSubmit');

      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            errorText.textContent = '';

            const firstName = document.getElementById('firstName').value.trim();
            const lastName = document.getElementById('lastName').value.trim();
            const nationalId = document.getElementById('nationalId').value.trim();
            const licenseNumber = document.getElementById('licenseNumber').value.trim();
            const phone = sessionStorage.getItem('otp_phone');

            if (!firstName || !lastName) {
                  errorText.textContent = 'First name and last name are required';
                  return;
            }

            submitBtn.textContent = 'Saving...';

            try {
                  const res = await fetch('/accounts/api/v1/profile/complete/', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        credentials: 'include',
                        body: JSON.stringify({
                              first_name: firstName,
                              last_name: lastName,
                              national_id: nationalId,
                              license_number: licenseNumber
                        })
                  });

                  if (res.ok) {
                        window.location.href = '/';
                  } else {
                        errorText.textContent = 'Failed to save profile';
                  }
            } catch (err) {
                  errorText.textContent = 'Connection error';
            } finally {
                  submitBtn.textContent = 'Complete Profile';
            }
      });
});