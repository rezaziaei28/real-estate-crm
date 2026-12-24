document.addEventListener('DOMContentLoaded', () => {
      const form = document.getElementById('verifyForm');
      const otpInputs = document.querySelectorAll('.otp-row input');
      const errorText = document.getElementById('authError');
      const submitBtn = document.getElementById('authSubmit');
      const phone = sessionStorage.getItem('otp_phone');
      const demoCode = document.getElementById('demoCode');
      const timerEl = document.getElementById('timer');

      if (!phone) {
            window.location.href = '/accounts/login/';
            return;
      }

      // --- Show Demo Code ---
      fetch('/accounts/api/v1/otp/demo/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ phone_number: phone })
      })
      .then(res => res.json())
      .then(data => {
            if (data.code) {
                  demoCode.textContent = data.code;
            }
      })
      .catch(() => {
            demoCode.textContent = '------';
      });

      // --- Timer Logic ---
      let timeLeft = 120;
      const countdown = setInterval(() => {
            if (timeLeft <= 0) {
                  clearInterval(countdown);
                  timerEl.textContent = '00:00';
                  return;
            }
            timeLeft--;
            const m = Math.floor(timeLeft / 60);
            const s = timeLeft % 60;
            timerEl.textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
      }, 1000);

      // --- OTP Input Focus Logic ---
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

      // --- Form Submit (Verify OTP) ---
      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            errorText.textContent = '';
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
                  body: JSON.stringify({ phone_number: phone, code: code })
                  });

                  if (res.ok) {
                  const data = await res.json();
                  sessionStorage.removeItem('otp_phone');
                  window.location.href = data.redirect_to || '/';
                  } else {
                  errorText.textContent = 'Invalid verification code';
                  }
            } catch (err) {
                  errorText.textContent = 'Connection error';
            } finally {
                  submitBtn.textContent = 'Verify & Login';
            }
      });
});