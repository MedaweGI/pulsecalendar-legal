/* Section « La vue Flux » de l'accueil : la page de l'app avance avec le défilement.
   Rien n'est chargé avant que la section approche ; les animations se mettent en
   pause hors de l'écran, et restent fixes si la personne a réduit les animations. */
(function () {
  var wrap = document.getElementById("flux-scrolly"); if (!wrap) return;
  var toile = wrap.querySelector(".flux-toile"), P = [].slice.call(wrap.querySelectorAll(".scrolly-step"));
  // Paris en français, Miami dans les autres langues : haut de chaque tuile animée, et bas de page.
  var JOURS = { fr: { run: 627, rain: 4156, storm: 5222, night: 6167, bas: 4668, x: 338 },
                en: { run: 628, leave: 3260, rain: 4156, storm: 5222, night: 6129, bas: 4629, x: 372 } };
  var V = 2, page = null, theme = "", langue = "", jour = JOURS.en;
  var calme = matchMedia("(prefers-reduced-motion: reduce)").matches, vu = false, attend = false;
  function img(nom, classe) { var i = new Image(); i.alt = ""; i.decoding = "async"; if (classe) i.className = classe; i.src = dossier() + nom + "_" + theme + ".webp?v=" + V; return i; }
  function dossier() { return "/assets/flux/" + (langue === "fr" ? "fr/" : ""); }
  function monte() {
    var t = document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark";
    var l = (document.documentElement.lang || "fr").slice(0, 2) === "fr" ? "fr" : "en";
    if (t === theme && l === langue) return; theme = t; langue = l; jour = JOURS[l]; P[P.length - 1].dataset.y = jour.bas; toile.textContent = ""; toile.classList.toggle("flux-sombre", t === "dark");
    page = document.createElement("div"); page.className = "flux-page"; var fond = img("page"), ici = page, j = jour; page.appendChild(fond);
    // Les tuiles animées attendent leur page : jamais une tuile seule sur un écran vide.
    if (!calme) fond.onload = function () { Object.keys(j).forEach(function (k) {
      if (k === "bas" || k === "x") return;
      var v = document.createElement("video"); v.muted = v.loop = v.playsInline = true; v.preload = "none";
      v.style.top = (j[k] - 590) + "px"; v.style.left = j.x + "px"; v.style.width = (1168 - j.x) + "px"; v.src = dossier() + t + "_" + k + ".mp4?v=" + V; ici.appendChild(v);
    }); demande(); };
    toile.appendChild(page); toile.appendChild(img("haut", "flux-haut"));
    [[61, 2430, 131, 131], [322, 2430, 563, 131], [1014, 2430, 132, 131], [1038, 2243, 120, 120]].forEach(function (r) {
      var s = document.createElement("span"); s.className = "flux-verre";
      s.style.cssText = "left:" + r[0] + "px;top:" + r[1] + "px;width:" + r[2] + "px;height:" + r[3] + "px"; toile.appendChild(s);
    });
    toile.appendChild(bas());
  }
  // La barre du bas n'a pas de texte : la même partout.
  function bas() { var i = new Image(); i.alt = ""; i.className = "flux-bas"; i.src = "/assets/flux/bas_" + theme + ".webp?v=" + V; return i; }
  function pose() {
    attend = false; if (!page) return;
    var etroit = innerWidth < 981, mi = innerHeight * (etroit ? 0.74 : 0.5), b = 0, v = +P[0].dataset.y;
    var c = P.map(function (p) { var r = p.getBoundingClientRect(); return r.top + (etroit ? Math.min(r.height / 2, 110) : r.height / 2); });
    for (var i = 0; i < P.length - 1; i++) {
      var k = Math.max(0, Math.min(1, (mi - c[i]) / (c[i + 1] - c[i]))); if (!k) continue;
      var e = Math.max(0, Math.min(1, (k - 0.25) / 0.5)), q = e * e * (3 - 2 * e);
      v = +P[i].dataset.y + (P[i + 1].dataset.y - P[i].dataset.y) * q;
    }
    page.style.transform = "translateY(" + (-v) + "px)";
    c.forEach(function (x, i) { if (Math.abs(x - mi) < Math.abs(c[b] - mi)) b = i; });
    P.forEach(function (p, i) { p.classList.toggle("on", i === b); });
    // Seules les tuiles visibles tournent.
    [].forEach.call(page.querySelectorAll("video"), function (f) {
      var y = parseFloat(f.style.top) - v, la = vu && y > -1000 && y < 2100;
      if (la && f.paused) { var r = f.play(); if (r) r.catch(function () {}); } else if (!la && !f.paused) f.pause();
    });
  }
  function demande() { if (!attend) { attend = true; requestAnimationFrame(pose); } }
  new IntersectionObserver(function (x) { vu = x[x.length - 1].isIntersecting; if (vu) monte(); demande(); }, { rootMargin: "1400px 0px" }).observe(wrap);
  new MutationObserver(function () { if (page) { monte(); demande(); } }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme", "lang"] });
  addEventListener("scroll", demande, { passive: true }); addEventListener("resize", demande);
})();
