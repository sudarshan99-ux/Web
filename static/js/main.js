// ===== BookNest — Main JavaScript =====

document.addEventListener('DOMContentLoaded', function () {

  // ===== REGISTRATION FORM VALIDATION =====
  const registerForm = document.getElementById('registerForm');
  if (registerForm) {
    registerForm.addEventListener('submit', function (e) {
      let isValid = true;

      const username = document.getElementById('username').value.trim();
      const email = document.getElementById('email').value.trim();
      const password = document.getElementById('password').value;
      const confirmPwd = document.getElementById('confirmPassword').value;

      // Username check
      if (username.length < 3) {
        showError('usernameError', 'Username must be at least 3 characters.');
        isValid = false;
      } else clearError('usernameError');

      // Email check
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      if (!emailRegex.test(email)) {
        showError('emailError', 'Please enter a valid email address.');
        isValid = false;
      } else clearError('emailError');

      // Password check
      if (password.length < 8) {
        showError('passwordError', 'Password must be at least 8 characters.');
        isValid = false;
      } else if (password !== confirmPwd) {
        showError('passwordError', 'Passwords do not match.');
        isValid = false;
      } else clearError('passwordError');

      if (!isValid) e.preventDefault();
    });

    // Real-time password strength indicator
    const pwd = document.getElementById('password');
    if (pwd) {
      pwd.addEventListener('input', function () {
        const strength = getPasswordStrength(this.value);
        let el = document.getElementById('pwdStrength');
        if (!el) {
          el = document.createElement('div');
          el.id = 'pwdStrength';
          el.className = 'small mt-1';
          this.parentNode.appendChild(el);
        }
        el.textContent = 'Strength: ' + strength.label;
        el.style.color = strength.color;
      });
    }
  }

  // ===== PASSWORD STRENGTH =====
  function getPasswordStrength(pwd) {
    if (pwd.length === 0) return { label: '', color: '' };
    if (pwd.length < 6) return { label: 'Weak', color: 'red' };
    if (pwd.length < 10) return { label: 'Fair', color: 'orange' };
    if (/[A-Z]/.test(pwd) && /[0-9]/.test(pwd)) return { label: 'Strong', color: 'green' };
    return { label: 'Good', color: '#2E75B6' };
  }

  // ===== HELPERS =====
  function showError(id, msg) {
    const el = document.getElementById(id);
    if (el) { el.textContent = msg; el.style.display = 'block'; }
  }
  function clearError(id) {
    const el = document.getElementById(id);
    if (el) { el.textContent = ''; el.style.display = 'none'; }
  }

  // ===== AUTO DISMISS FLASH MESSAGES =====
  const alerts = document.querySelectorAll('.alert-dismissible');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      const bsAlert = bootstrap.Alert.getInstance(alert);
      if (bsAlert) bsAlert.close();
      else alert.style.display = 'none';
    }, 4500);
  });

  // ===== SEARCH INPUT HINT =====
  const searchInput = document.querySelector('input[name="q"]');
  if (searchInput) {
    searchInput.addEventListener('keypress', function (e) {
      if (e.key === 'Enter') this.closest('form').submit();
    });
  }

  // ===== CONFIRM DELETE =====
  document.querySelectorAll('[data-confirm]').forEach(function (el) {
    el.addEventListener('click', function (e) {
      if (!confirm(this.dataset.confirm)) e.preventDefault();
    });
  });

});
