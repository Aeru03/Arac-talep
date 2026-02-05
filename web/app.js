const counts = {
  totalRoles: 6,
  totalSteps: 5,
};

function setStats() {
  const rolesEl = document.getElementById('roleCount');
  const stepsEl = document.getElementById('stepCount');
  if (rolesEl) rolesEl.textContent = `Rol Sayısı: ${counts.totalRoles}`;
  if (stepsEl) stepsEl.textContent = `Adım Sayısı: ${counts.totalSteps}`;
}

function toggleTheme() {
  const current = document.body.dataset.theme;
  if (current === 'light') {
    document.body.dataset.theme = 'dark';
    document.documentElement.style.setProperty('--bg', '#0f172a');
    document.documentElement.style.setProperty('--panel', '#111827');
    document.documentElement.style.setProperty('--card', '#1f2937');
    document.documentElement.style.setProperty('--text', '#e5e7eb');
    document.documentElement.style.setProperty('--muted', '#9ca3af');
  } else {
    document.body.dataset.theme = 'light';
    document.documentElement.style.setProperty('--bg', '#e5e7eb');
    document.documentElement.style.setProperty('--panel', '#f3f4f6');
    document.documentElement.style.setProperty('--card', '#ffffff');
    document.documentElement.style.setProperty('--text', '#111827');
    document.documentElement.style.setProperty('--muted', '#4b5563');
  }
}

window.addEventListener('DOMContentLoaded', () => {
  setStats();
  const toggleBtn = document.getElementById('themeToggle');
  if (toggleBtn) {
    toggleBtn.addEventListener('click', toggleTheme);
  }
});
