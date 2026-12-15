// Shared nav + footer injector for Pulse Calendar SEO sub-pages
(function () {
  const path = window.location.pathname;
  const segs = path.split('/').filter(Boolean);
  // depth = how many directories deep from root the current file lives.
  // GitHub Pages sert TOUJOURS les index de répertoire avec un slash final
  // (/features → 301 → /features/). Donc : slash final = index de répertoire
  // (tous les segments sont des dossiers) ; sinon = fichier (extensionless ou
  // .html), dont le dernier segment est le nom de fichier. Ce test gère
  // correctement /features/ (dossier) ET /features/smart-calendar (fichier
  // extensionless = l'URL canonique), là où l'ancien "segs.length - 1"
  // cassait les liens sur /features/.
  const isDirIndex = path.endsWith('/');
  const depth = isDirIndex ? segs.length : Math.max(0, segs.length - 1);
  const home = depth === 0 ? './' : '../'.repeat(depth);

  const NAV = `
<nav class="nav">
  <div class="nav-inner">
    <a href="${home}index.html" class="nav-brand">
      <img src="${home}assets/pulse-app-icon-v3.png" alt="" style="width:28px;height:28px;object-fit:contain;flex:none;filter:drop-shadow(0 4px 12px rgba(134,134,139,0.3))">
      <span>Pulse Calendar</span>
    </a>
    <div class="nav-links">
      <a href="${home}index.html#features">Fonctionnalités</a>
      <a href="${home}index.html#themes">Thèmes</a>
      <a href="${home}index.html#pricing">Premium</a>
      <a href="${home}index.html#faq">FAQ</a>
      <details class="nav-apps"><summary>Nos Apps</summary><div class="nav-apps-menu"><a href="${home}index.html"><img src="${home}assets/pulse-app-icon-v3.png" alt="" width="24" height="24"/>Pulse Calendar</a><a href="${home}family/"><img src="${home}family/pulse-family-favicon.png" alt="" width="24" height="24"/>Pulse Family</a><a href="${home}depart/"><img src="${home}depart/depart-icon.png" alt="" width="24" height="24"/>Départ</a><a href="${home}drop/"><img src="${home}drop/drop-icon.png" alt="" width="24" height="24"/>Pulse Drop</a></div></details>
    </div>
    <a href="https://apps.apple.com/app/pulsecalendar/id6764295184" class="nav-cta" target="_blank" rel="noopener">Télécharger</a>
  </div>
</nav>`;

  const FOOTER = `
<footer>
  <div class="foot-inner">
    <div class="foot-brand">
      <a href="${home}index.html" class="nav-brand">
        <img src="${home}assets/pulse-app-icon-v3.png" alt="" style="width:28px;height:28px;object-fit:contain;flex:none;filter:drop-shadow(0 4px 12px rgba(134,134,139,0.3))">
        <span>Pulse Calendar</span>
      </a>
      <p>Smart calendar app et anti-procrastination coach pour iPhone, iPad, Mac et Apple Watch. Intelligence on-device.</p>
      <p style="margin-top:10px;font-size:12px;color:var(--text-3)">🇫🇷 🇨🇦 🇺🇸 🇬🇧 🇦🇺 🇪🇸 🇯🇵 🇩🇪 🇰🇷 🇸🇦 🇷🇺 🇨🇳 🇮🇹 🇧🇷 🇵🇹 🇳🇱 🇵🇱 🇸🇪 🇩🇰 🇳🇴 🇫🇮 🇨🇿 🇸🇰 🇭🇺 🇷🇴 🇭🇷 🇺🇦 🇬🇷 🇹🇷 🇮🇱 🇮🇳 🇹🇭 🇻🇳 🇮🇩 🇲🇾 🇹🇼 🇦🇩</p>
    </div>
    <div class="foot-col">
      <h4>Fonctionnalités</h4>
      <ul>
        <li><a href="${home}features/smart-calendar.html">Smart calendar app</a></li>
        <li><a href="${home}features/ai-calendar.html">Coach intelligent</a></li>
        <li><a href="${home}features/anti-procrastination.html">Anti-procrastination</a></li>
        <li><a href="${home}features/focus-planner.html">Focus planner iOS</a></li>
        <li><a href="${home}features/adhd-calendar.html">ADHD calendar app</a></li>
        <li><a href="${home}features/schedule-optimizer.html">Schedule optimizer</a></li>
      </ul>
    </div>
    <div class="foot-col">
      <h4>Ressources</h4>
      <ul>
        <li><a href="${home}index.html#faq">FAQ</a></li>
        <li><a href="${home}support/index.html">Support</a></li>
        <li><a href="${home}privacy.html">Confidentialité</a></li>
        <li><a href="${home}terms.html">Conditions</a></li>
        <li><a href="mailto:Contact@PulseCalendar.app">Contact</a></li>
        <li><a href="https://x.com/PulseCalendar" target="_blank" rel="noopener">X (Twitter)</a></li>
      </ul>
    </div>
  </div>
  <div class="foot-bottom">
    <span>© 2026 Pulse Calendar (PulseCalendar) · pulsecalendar.app</span>
    <span style="white-space:nowrap">Made with ♥ in France</span>
  </div>
</footer>`;

  const navMount = document.getElementById('nav-mount');
  const footerMount = document.getElementById('footer-mount');
  if (navMount) navMount.outerHTML = NAV;
  if (footerMount) footerMount.outerHTML = FOOTER;

  // Menu « Nos Apps » : refermé au clic à côté et avec Échap.
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.nav-apps[open]').forEach(function (d) { if (!d.contains(e.target)) d.open = false; });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('.nav-apps[open]').forEach(function (d) { d.open = false; });
  });
})();
