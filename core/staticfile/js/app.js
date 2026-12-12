/* =========================================================
   MALEKFLOW - APP LOGIC
   ========================================================= */

document.addEventListener('DOMContentLoaded', () => {
    const root = document.documentElement;
    const themeToggle = document.getElementById('themeToggle');
    const themeSwitchBtn = document.getElementById('themeSwitchBtn');
    const themeIcon = document.getElementById('themeIcon');
    
    // --- Theme Management ---
    function setTheme(theme) {
        root.setAttribute('data-theme', theme);
        localStorage.setItem('malekflow-theme', theme);
        
        if (themeIcon) {
            if (theme === 'dark') {
                themeIcon.innerHTML = '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" stroke="#a78bfa" fill="rgba(167, 139, 250, 0.15)"></path>';
            } else {
                themeIcon.innerHTML = '<circle cx="12" cy="12" r="5" stroke="#f59e0b" fill="rgba(245, 158, 11, 0.15)"></circle><line x1="12" y1="1" x2="12" y2="3" stroke="#f59e0b"></line><line x1="12" y1="21" x2="12" y2="23" stroke="#f59e0b"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64" stroke="#f59e0b"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78" stroke="#f59e0b"></line><line x1="1" y1="12" x2="3" y2="12" stroke="#f59e0b"></line><line x1="21" y1="12" x2="23" y2="12" stroke="#f59e0b"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36" stroke="#f59e0b"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22" stroke="#f59e0b"></line>';
            }
        }
    }

    // Initialize Theme
    const savedTheme = localStorage.getItem('malekflow-theme') || 'dark';
    setTheme(savedTheme);

    // Theme Toggle Logic
    function handleThemeToggle() {
        const current = root.getAttribute('data-theme');
        setTheme(current === 'dark' ? 'light' : 'dark');
    }

    if (themeToggle) {
        themeToggle.addEventListener('click', handleThemeToggle);
    }
    if (themeSwitchBtn) {
        themeSwitchBtn.addEventListener('click', handleThemeToggle);
    }

    // --- Mobile Sidebar ---
    const mobileBtn = document.getElementById('mobileMenuBtn');
    const sidebar = document.getElementById('sidebar');
    const closeBtn = document.getElementById('sidebarClose');

    if (mobileBtn && sidebar) {
        mobileBtn.addEventListener('click', () => sidebar.classList.add('open'));
    }
    if (closeBtn && sidebar) {
        closeBtn.addEventListener('click', () => sidebar.classList.remove('open'));
    }
});