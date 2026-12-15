document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('loginForm');
    const phoneStep = document.getElementById('phoneStep');
    const otpStep = document.getElementById('otpStep');
    const title = document.getElementById('authTitle');
    const subtitle = document.getElementById('authSubtitle');
    const submitBtn = document.getElementById('authSubmit');
    const errorText = document.getElementById('authError');
    const phoneInput = document.getElementById('phone');
    const otpInputs = document.querySelectorAll('.otp-row input');

    let isOtpStep = false;
    let currentPhone = '';

    // OTP input focus logic
    otpInputs.forEach((input, index) => {
        input.addEventListener('input', () => {
            if (input.value.length === 1 && index < otpInputs.length - 1) {
                otpInputs[index + 1].focus();
            }
        });
        input.addEventListener('keydown', (e) => {
            if (e.key === 'Backspace' && !input.value && index > 0) {
                otpInputs[index - 1].focus();
            }
        });
    });

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        errorText.textContent = '';

        if (!isOtpStep) {
            // Step 1: Request OTP
            const phone = phoneInput.value.trim();
            if (!/^09\d{9}$/.test(phone)) {
                errorText.textContent = 'Invalid phone number';
                return;
            }
            currentPhone = phone;
            submitBtn.textContent = 'Sending...';

            try {
                const res = await fetch('/accounts/api/v1/otp/request/', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ phone_number: currentPhone })
                });

                if (res.ok) {
                    // Show OTP step
                    isOtpStep = true;
                    phoneStep.classList.add('hidden');
                    otpStep.classList.remove('hidden');
                    title.textContent = 'Verification Code';
                    subtitle.textContent = 'Enter the 6-digit code sent to your phone.';
                    submitBtn.textContent = 'Verify & Login';
                    otpInputs[0].focus();
                } else {
                    errorText.textContent = 'Failed to send code';
                }
            } catch (err) {
                errorText.textContent = 'Connection error';
            } finally {
                if (!isOtpStep) submitBtn.textContent = 'Get Login Code';
            }

        } else {
            // Step 2: Verify OTP
            const code = Array.from(otpInputs).map(i => i.value).join('');
            if (code.length !== 6) {
                errorText.textContent = 'Please enter the full 6-digit code';
                return;
            }
            submitBtn.textContent = 'Verifying...';

            try {
                const res = await fetch('/accounts/api/v1/otp/verify/', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ phone_number: currentPhone, code: code })
                });

                if (res.ok) {
                    window.location.href = '/'; // Redirect to home page
                } else {
                    errorText.textContent = 'Invalid verification code';
                }
            } catch (err) {
                errorText.textContent = 'Connection error';
            } finally {
                submitBtn.textContent = 'Verify & Login';
            }
        }
    });
});