document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('loginForm');
    const phoneInput = document.getElementById('phone');
    const errorText = document.getElementById('authError');
    const submitBtn = document.getElementById('authSubmit');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        errorText.textContent = '';
        const phone = phoneInput.value.trim();

        if (!/^09\d{9}$/.test(phone)) {
            errorText.textContent = 'Invalid phone number';
            return;
        }

        submitBtn.textContent = 'Sending...';

        try {
            const res = await fetch('/accounts/api/v1/otp/request/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ phone_number: phone })
            });

            if (res.ok) {
                // Save phone in sessionStorage and redirect to verify page
                sessionStorage.setItem('otp_phone', phone);
                window.location.href = '/accounts/verify/';
            } else {
                errorText.textContent = 'Failed to send code';
            }
        } catch (err) {
            errorText.textContent = 'Connection error';
        } finally {
            submitBtn.textContent = 'Get Login Code';
        }
    });
});