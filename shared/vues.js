/* Sections « Les vues » et « Visio » de l'accueil : Paris en français, Miami dans les autres langues.
   Rien n'est chargé avant que la section approche ; les vues défilent seules jusqu'au premier appui. */
(function () {
  var V = 1, calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function langue() { return (document.documentElement.lang || "fr").slice(0, 2) === "fr" ? "fr" : "en"; }
  // Site clair : thème « Noir et Blanc ». Site sombre : « Noir Absolu · Rouge » (Mehdi, 31/12/2026).
  function theme() { return document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark"; }
  function src(nom) { return "/assets/vues/" + langue() + "/" + nom + "_" + theme() + ".webp?v=" + V; }
  function image(nom, ecran) {
    var i = new Image(); i.alt = ""; i.decoding = "async"; i.dataset.vue = nom; i.src = src(nom); ecran.appendChild(i); return i;
  }
  function approche(el, fait) {
    var o = new IntersectionObserver(function (x) { if (x[x.length - 1].isIntersecting) { o.disconnect(); fait(); } }, { rootMargin: "900px 0px" });
    o.observe(el);
  }
  // À chaque changement de langue ou de thème : les bons écrans, et la phrase du téléphone.
  var suite = [];
  new MutationObserver(function () { suite.forEach(function (f) { f(); }); }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang", "data-theme"] });
  function refait(ecran) { [].forEach.call(ecran.querySelectorAll("img"), function (i) { var s = src(i.dataset.vue); if (i.getAttribute("src") !== s) i.src = s; }); }

  var visio = document.querySelector("#visio .iphone-screen");
  if (visio) approche(visio, function () { image("visio", visio).className = "on"; suite.push(function () { refait(visio); }); });

  var bloc = document.getElementById("vues"); if (!bloc) return;
  var ecran = bloc.querySelector(".iphone-screen"), noms = [].slice.call(bloc.querySelectorAll(".vue"));
  var liste = bloc.querySelector(".vues-noms"), dit = bloc.querySelector(".vues-dit"), imgs = [], ici = 0, auto = 0, vu = false;
  function phrase() { dit.textContent = noms[ici].querySelector("i").textContent; }
  function va(k) {
    ici = k;
    noms.forEach(function (b, j) { b.classList.toggle("on", j === k); b.setAttribute("aria-pressed", j === k ? "true" : "false"); });
    imgs.forEach(function (i, j) { i.classList.toggle("on", j === k); });
    phrase();
    if (innerWidth <= 980) {
      var a = noms[k].getBoundingClientRect(), l = liste.getBoundingClientRect();
      liste.scrollBy({ left: document.documentElement.dir === "rtl" ? a.right - l.right : a.left - l.left, behavior: calme ? "auto" : "smooth" });
    }
  }
  noms.forEach(function (b, k) { b.addEventListener("click", function () { clearInterval(auto); auto = -1; va(k); }); });
  phrase();
  approche(bloc, function () {
    imgs = noms.map(function (b) { return image(b.dataset.vue, ecran); }); va(ici);
    suite.push(function () { refait(ecran); setTimeout(phrase, 60); });
    if (calme) return;
    new IntersectionObserver(function (x) {
      vu = x[x.length - 1].isIntersecting; if (auto === -1) return;
      clearInterval(auto); auto = vu ? setInterval(function () { va((ici + 1) % noms.length); }, 3200) : 0;
    }, { threshold: .35 }).observe(bloc);
  });
})();
