// ============ SIDEBAR TOGGLE ============
let sidebarOpen = false;

function toggleSidebar() {
  const sidebar = document.getElementById('sidebar');
  const overlay = document.getElementById('sidebarOverlay');
  const hamburger = document.getElementById('hamburgerBtn');

  if (sidebarOpen) {
    sidebarOpen = false;
    sidebar.classList.add('-translate-x-full', 'sidebar-hidden');
    sidebar.classList.remove('sidebar-open');
    overlay.classList.remove('visible');
    if (hamburger) hamburger.classList.remove('is-open');
    setTimeout(() => { if (!sidebarOpen) overlay.classList.add('hidden'); }, 450);
  } else {
    sidebarOpen = true;
    overlay.classList.remove('hidden');
    void overlay.offsetWidth;
    overlay.classList.add('visible');
    sidebar.classList.remove('-translate-x-full', 'sidebar-hidden');
    sidebar.classList.add('sidebar-open');
    if (hamburger) hamburger.classList.add('is-open');
  }
}

function closeSidebarMobile() {
  if (window.innerWidth < 1024 && sidebarOpen) {
    toggleSidebar();
  }
}

// ============ HTMX PAGE NAVIGATION ============
function setActivePage(el, title, breadcrumb) {
  // Update page title & breadcrumb
  document.getElementById('pageTitle').textContent = title;
  document.getElementById('breadcrumb').textContent = breadcrumb;
  document.title = 'DentaCare - ' + title;

  // Update active sidebar link
  document.querySelectorAll('.sidebar-link').forEach(link => link.classList.remove('active'));
  if (el) el.classList.add('active');

  // Close dropdowns
  closeAllDropdowns();

  // Scroll to top
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ============ MOBILE SEARCH ============
let mobileSearchOpen = false;

function toggleMobileSearch() {
  const overlay = document.getElementById('mobileSearchOverlay');
  const input = document.getElementById('mobileSearchInput');

  if (mobileSearchOpen) {
    mobileSearchOpen = false;
    overlay.classList.remove('search-active');
    input.blur();
  } else {
    mobileSearchOpen = true;
    overlay.classList.add('search-active');
    setTimeout(() => input.focus(), 350);
  }
}

function clearMobileSearch() {
  const input = document.getElementById('mobileSearchInput');
  const clearBtn = document.getElementById('mobileSearchClear');
  input.value = '';
  clearBtn.classList.add('hidden');
  input.focus();
}

// ============ DROPDOWNS ============
function toggleNotifications() {
  const dd = document.getElementById('notificationsDropdown');
  const pd = document.getElementById('profileDropdown');
  pd.classList.add('hidden');
  dd.classList.toggle('hidden');
}

function toggleProfileMenu() {
  const pd = document.getElementById('profileDropdown');
  const dd = document.getElementById('notificationsDropdown');
  dd.classList.add('hidden');
  pd.classList.toggle('hidden');
}

function closeAllDropdowns() {
  const nd = document.getElementById('notificationsDropdown');
  const pd = document.getElementById('profileDropdown');
  if (nd) nd.classList.add('hidden');
  if (pd) pd.classList.add('hidden');
}

// ============ MODALS (HTMX-friendly) ============
function openModal(id) {
  const modal = document.getElementById(id);
  if (!modal) return;
  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  // Trigger animation
  requestAnimationFrame(() => {
    modal.querySelector('.modal-backdrop').classList.add('modal-visible');
    modal.querySelector('.modal-content').classList.add('modal-visible');
  });
}

function closeModal(id) {
  const modal = document.getElementById(id);
  if (!modal) return;
  modal.querySelector('.modal-backdrop').classList.remove('modal-visible');
  modal.querySelector('.modal-content').classList.remove('modal-visible');
  setTimeout(() => {
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }, 300);
}

// ============ CHART HELPERS ============
// Destroy existing chart before creating new one (prevents HTMX reload issues)
window.chartInstances = {};

function createChart(canvasId, config) {
  const ctx = document.getElementById(canvasId);
  if (!ctx) return null;
  // Destroy existing instance
  if (window.chartInstances[canvasId]) {
    window.chartInstances[canvasId].destroy();
  }
  window.chartInstances[canvasId] = new Chart(ctx, config);
  return window.chartInstances[canvasId];
}

// ============ INIT ============
document.addEventListener('DOMContentLoaded', function() {
  // Mobile search input clear button
  const mInput = document.getElementById('mobileSearchInput');
  const clearBtn = document.getElementById('mobileSearchClear');
  if (mInput && clearBtn) {
    mInput.addEventListener('input', function() {
      clearBtn.classList.toggle('hidden', this.value.length === 0);
    });
  }

  // Close dropdowns on outside click
  document.addEventListener('click', function(e) {
    const notifBtn = e.target.closest('[onclick="toggleNotifications()"]');
    const profBtn = e.target.closest('[onclick="toggleProfileMenu()"]');
    const notifDD = document.getElementById('notificationsDropdown');
    const profDD = document.getElementById('profileDropdown');

    if (notifDD && !notifBtn && !notifDD.contains(e.target)) notifDD.classList.add('hidden');
    if (profDD && !profBtn && !profDD.contains(e.target)) profDD.classList.add('hidden');
  });

  // Escape key handlers
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
      if (mobileSearchOpen) toggleMobileSearch();
      closeAllDropdowns();
    }
  });
});

// ============ HTMX EVENTS ============
// After HTMX swaps content, run any inline scripts in the partial
document.addEventListener('htmx:afterSettle', function(e) {
  // Execute scripts inside loaded partials
  const scripts = e.detail.target.querySelectorAll('script');
  scripts.forEach(script => {
    const newScript = document.createElement('script');
    if (script.src) {
      newScript.src = script.src;
    } else {
      newScript.textContent = script.textContent;
    }
    document.head.appendChild(newScript);
    setTimeout(() => newScript.remove(), 100);
  });
});
