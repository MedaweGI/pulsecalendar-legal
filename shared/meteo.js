/* Section « La page Météo » de l'accueil : la journée passe avec le défilement, sous le vrai ciel de l'app.
   Le ciel n'est chargé qu'à l'approche de la section et ne tourne que lorsqu'on la voit. Sans WebGL2,
   il reste un dégradé ; si la personne a réduit les animations, le ciel ne bouge qu'avec le défilement. */
(function () {
  var R = document.getElementById("meteo"); if (!R) return;
  function q(s) { return R.querySelector(s); }
  var deg = q(".ciel-deg"), li = q(".ciel-li"), piste = q(".ciel-piste"), ouvre = q(".ciel-ouvre"), scene = q(".ciel-scene");
  var mots = [].slice.call(R.querySelectorAll(".ciel-mot span")), phrases = [].slice.call(R.querySelectorAll(".ciel-phrases p"));
  var fond = [q(".ciel-dit"), q(".ciel-cote"), q(".ciel-trait"), q(".ciel-voile")];
  // Paris en français, Miami dans les autres langues, comme la section Flux. [heure, ciel, température, vent en km/h]
  var J = {
    fr: { ville: "Paris", soleil: [7.75, 19.4], plages: [[0, "clair", 13, 6], [7.6, "soleil", 15, 7], [10, "eclaircies", 18, 10], [12, "nuages", 19, 22], [14, "pluie", 17, 25], [16, "orage", 16, 35], [19, "clair", 14, 8]],
      dits: [8.3, 12.8, 14.8, 16.9, 21], mots: { clair: "Ciel dégagé", soleil: "Ensoleillé", eclaircies: "Éclaircies", nuages: "Nuageux", pluie: "Pluie", orage: "Orage" },
      rdv: [[8, 8.75, "Footing", "#FF9F0A"], [9.5, 10.5, "Point d'équipe", "#5E5CE6"], [12.5, 13.5, "Déjeuner avec Emma", "#0A84FF"], [14.5, 15.5, "Rendez-vous client", "#5E5CE6"], [16.5, 17.5, "Sortie d'école", "#FF2D55"], [20, 22, "Dîner avec Liam", "#0A84FF"]] },
    en: { ville: "Miami", soleil: [7.1, 19.2], plages: [[0, "clair", 68, 6], [7, "soleil", 70, 7], [9, "eclaircies", 75, 10], [12, "nuages", 77, 22], [14, "pluie", 73, 25], [16, "orage", 72, 35], [19, "clair", 68, 8]],
      dits: [7.5, 12.8, 14.8, 17.3, 21], mots: { clair: "Clear", soleil: "Mostly Clear", eclaircies: "Partly Cloudy", nuages: "Cloudy", pluie: "Rain", orage: "Thunderstorm" },
      rdv: [[7, 7.75, "Morning run", "#FF9F0A"], [9.5, 10.5, "Team breakfast", "#5E5CE6"], [12.5, 13.5, "Lunch with Emma", "#0A84FF"], [14.5, 15.5, "Client visit", "#5E5CE6"], [17, 18, "Pick up the kids", "#FF2D55"], [20, 22, "Dinner with Liam", "#0A84FF"]] }
  };
  var PH = 104, H0 = 5, H1 = 24, langue = "", L = J.en, h = 5.6, but = 5.6, moteur = null, vu = false, pret = false, demande = false, der = 0, dessine = "", reste = 0, taille = 0, budget = 800000, lent = 0, essais = 0;
  var calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function borne(x, a, b) { return Math.min(b, Math.max(a, x)); }
  function temps(x) { var p = L.plages[0]; L.plages.forEach(function (y) { if (y[0] <= x + .001) p = y; }); return p; }
  function nuit(x) { return x < L.soleil[0] - .2 || x >= 19; }
  function melange(c, k) { var n = [18, 23, 33]; return [1, 3, 5].map(function (i, j) { return Math.round(parseInt(c.slice(i, i + 2), 16) * k + n[j] * (1 - k)); }).join(","); }
  function heure(x) { var m = Math.round(x * 60) % 1440, H = Math.floor(m / 60), M = ("0" + m % 60).slice(-2); return langue === "fr" ? H + ":" + M : (H % 12 || 12) + ":" + M + (H < 12 ? " AM" : " PM"); }
  function ronde(x) { return langue === "fr" ? (x % 24) + " h" : (x % 12 || 12) + (x % 24 < 12 ? " AM" : " PM"); }
  function icone(c, n) {
    var NU = "M9 21a5.500 5.500 0 0 1-.4-11A8 8 0 0 1 24 11.400 4.900 4.900 0 0 1 23.600 21z", s = "";
    function sol(x, y, r) { var o = '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="#FFC21A"/>'; for (var i = 0; i < 8; i++) { var a = i * Math.PI / 4, C = Math.cos(a), S = Math.sin(a); o += '<line x1="' + (x + C * (r + 2.3)) + '" y1="' + (y + S * (r + 2.3)) + '" x2="' + (x + C * (r + 4.4)) + '" y2="' + (y + S * (r + 4.4)) + '" stroke="#FFC21A" stroke-width="1.800" stroke-linecap="round"/>'; } return o; }
    if (c === "soleil" || c === "clair") s = n ? '<path d="M20.500 18.800A9 9 0 1 1 13 5.200a7.400 7.400 0 0 0 7.500 13.600z" fill="#669FFF"/><path d="M22 4l1 2.600 2.600 1-2.600 1-1 2.600-1-2.600-2.600-1 2.600-1zM26.500 10l.6 1.600 1.600.6-1.600.6-.6 1.600-.6-1.600-1.600-.6 1.600-.6z" fill="#FFC21A"/>' : sol(16, 14, 5.4);
    else {
      if (c === "eclaircies") s = sol(21.5, 10, 4.6);
      s += '<path d="' + NU + '" fill="#CDD7E6" transform="translate(' + (c === "eclaircies" ? "-3 2" : c === "nuages" ? "0 0" : "0 -4") + ')"/>';
      if (c === "pluie" || c === "orage") s += (c === "pluie" ? [10, 15, 20, 25] : [9.5, 24]).map(function (x) { return '<line x1="' + x + '" y1="20.500" x2="' + (x - 2) + '" y2="25.500" stroke="#3E9BFF" stroke-width="2" stroke-linecap="round"/>'; }).join("");
      if (c === "orage") s += '<path d="M17.500 18.500l-4 5h3l-1.500 4 5-5.500h-3l2-3.500z" fill="#FFC21A"/>';
    }
    return '<svg viewBox="0 0 32 28">' + s + "</svg>";
  }
  function bande() {
    var o = "", x;
    for (x = H0; x <= H1; x++) { var p = temps(x % 24); o += '<div class="ciel-h" style="top:' + (x - H0) * PH + 'px"><i>' + ronde(x) + "</i><b>" + p[2] + "°</b>" + icone(p[1], nuit(x % 24)) + "</div>"; }
    L.rdv.forEach(function (r) {
      var p = temps(r[0]), k = p[1] === "pluie" || p[1] === "orage" ? (langue === "fr" ? " · 80 %" : " · 80%") : "";
      o += '<div class="ciel-rdv" style="top:' + (r[0] - H0) * PH + "px;height:" + ((r[1] - r[0]) * PH - 1) + "px;background:rgba(" + melange(r[3], .3) + ",.92);border-color:rgb(" + melange(r[3], .58) + ')"><b>' + r[2] + "</b><span>" + heure(r[0]) + " – " + heure(r[1]) + "<br>" + p[2] + "° · " + L.mots[p[1]] + k + "</span></div>";
    });
    piste.innerHTML = o;
  }
  function parle() {
    var l = (document.documentElement.lang || "fr").slice(0, 2) === "fr" ? "fr" : "en"; if (l === langue) return;
    langue = l; L = J[l]; dessine = ""; bande(); if (moteur) moteur.o.soleil = L.soleil;
  }
  function allume() {
    if (!pret || !window.PulseCiel) return;
    if (moteur) { moteur.fin(); moteur = null; }
    var v = q(".ciel-toile"), cv = document.createElement("canvas"), W = scene.clientWidth, H = scene.clientHeight, k = Math.sqrt(Math.min(1, budget / (W * H)));
    cv.className = "ciel-toile"; cv.setAttribute("aria-hidden", "true"); cv.width = Math.round(W * k); cv.height = Math.round(H * k); v.parentNode.replaceChild(cv, v); taille = W;
    try { moteur = new window.PulseCiel(cv, { zoom: 1, base: .05, haut: 30, vitre: .55, soleil: L.soleil }); cv.classList.add("la"); } catch (e) { moteur = null; pret = false; }
    cv.addEventListener("webglcontextlost", function () { if (moteur && moteur.cv === cv) { moteur = null; cv.classList.remove("la"); } });
    lent = 0; dessine = "";
  }
  function charge() {
    if (demande) return; demande = true; var s = document.createElement("script"); s.src = "/shared/ciel.js?v=2"; s.onload = function () { pret = true; allume(); }; document.head.appendChild(s);
  }
  function pose() {
    var r = R.getBoundingClientRect(), f = borne(-r.top / (r.height - innerHeight), 0, 1), a = borne((f - .03) / .09, 0, 1);
    but = 5.6 + borne((f - .07) / .9, 0, 1) * 17;
    ouvre.style.opacity = 1 - borne(a * 2, 0, 1); ouvre.style.visibility = a >= .5 ? "hidden" : "";
    fond.forEach(function (e) { e.style.opacity = borne(a * 2 - 1, 0, 1); });
  }
  function ecrit() {
    var p = temps(h), t = heure(h) + " · " + L.ville + " · " + (langue === "fr" ? "Vent " + p[3] + " km/h" : "Wind " + Math.round(p[3] * .621) + " mph");
    piste.style.transform = "translateY(" + -(h - H0) * PH + "px)";
    if (t === dessine) return; dessine = t; deg.textContent = p[2] + "°"; li.textContent = t;
    mots.forEach(function (m) { m.classList.toggle("la", m.dataset.c === p[1]); });
    var b = 0; L.dits.forEach(function (d, i) { if (Math.abs(d - h) < Math.abs(L.dits[b] - h)) b = i; });
    phrases.forEach(function (e, i) { e.style.opacity = i === b ? borne((1.5 - Math.abs(L.dits[i] - h)) / .5, 0, 1) : 0; });
    if (moteur) moteur.set({ heure: h, ciel: p[1], vent: p[3] });
  }
  function boucle(now) {
    if (!vu) return; requestAnimationFrame(boucle);
    if (now - der < 31) return; var dt = now - der; der = now; pose();
    var avant = h; h += (but - h) * (calme ? 1 : 1 - Math.exp(-Math.min(.1, dt / 1000) * 9)); if (Math.abs(but - h) < .002) h = but; ecrit();
    if (!moteur) return; if (h !== avant) reste = 16; if (calme && reste-- <= 0) return;
    moteur.frame(now);
    // Appareil lent : le ciel se dessine plus petit, deux fois au plus.
    lent = dt > 58 && dt < 400 ? lent + 1 : Math.max(0, lent - .5); if (lent > 24 && essais < 2) { essais++; budget *= .5; allume(); }
  }
  parle(); pose(); ecrit();
  new IntersectionObserver(function (x) { if (x[x.length - 1].isIntersecting) charge(); }, { rootMargin: "1200px 0px" }).observe(R);
  new IntersectionObserver(function (x) { var v = x[x.length - 1].isIntersecting; if (v && !vu) { vu = true; der = performance.now(); if (pret && !moteur) allume(); requestAnimationFrame(boucle); } else vu = v; }).observe(R);
  new MutationObserver(function () { parle(); ecrit(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  // Largeur changée (fenêtre, téléphone tourné) : le ciel se recalcule à la bonne taille, une fois le geste fini.
  var bouge = 0;
  new ResizeObserver(function () { clearTimeout(bouge); bouge = setTimeout(function () { if (moteur && scene.clientWidth !== taille) allume(); }, 200); }).observe(scene);
})();
