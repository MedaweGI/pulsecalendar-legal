/* Page « Toutes les fonctions » (/features/, 05/12/2026) : recherche, filtres et sommaire.
   La recherche lit le texte AFFICHÉ (donc traduit par i18n.js) au moment de la frappe, et
   surligne avec l'API CSS Custom Highlight : le DOM n'est jamais réécrit, la traduction
   (qui retient le texte français de chaque nœud) reste intacte au changement de langue. */
(function () {
  "use strict";
  var q = document.getElementById("af-q");
  var main = document.getElementById("af-main");
  if (!q || !main) return;
  var items = [].slice.call(main.querySelectorAll(".af-item"));
  var sections = [].slice.call(main.querySelectorAll(".af-cat"));
  var links = [].slice.call(document.querySelectorAll(".af-toc a"));
  var none = document.getElementById("af-none");
  var shownEl = document.getElementById("af-shown");
  var filter = "all";
  var total = items.length;

  function fold(s) {
    return (s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  }

  function highlight(term, visible) {
    if (!(window.CSS && CSS.highlights && window.Highlight)) return;
    CSS.highlights.delete("af-hit");
    if (!term) return;
    var ranges = [];
    visible.forEach(function (el) {
      var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      var n;
      while ((n = w.nextNode())) {
        var t = fold(n.nodeValue);
        // NFD + suppression des accents garde la même longueur que l'original pour le
        // français et la plupart des langues ; sinon on ne surligne pas ce nœud.
        if (t.length !== n.nodeValue.length) continue;
        var i = t.indexOf(term);
        while (i >= 0) {
          var r = new Range();
          r.setStart(n, i); r.setEnd(n, i + term.length);
          ranges.push(r);
          i = t.indexOf(term, i + term.length);
        }
      }
    });
    if (ranges.length) CSS.highlights.set("af-hit", new Highlight(ranges));
  }

  function apply(scroll) {
    var term = fold(q.value.trim());
    var shown = 0, visible = [];
    items.forEach(function (el) {
      var okF = filter === "all" ||
        (filter === "free" && !el.dataset.pro) ||
        (filter === "pro" && el.dataset.pro) ||
        (filter === "new" && el.dataset.new) ||
        (filter === el.dataset.dev);
      var ok = okF && (!term || fold(el.textContent).indexOf(term) >= 0);
      el.hidden = !ok;
      if (ok) { shown++; visible.push(el); }
    });
    sections.forEach(function (sec) {
      var n = sec.querySelectorAll(".af-item:not([hidden])").length;
      sec.hidden = n === 0;
      var a = document.querySelector('.af-toc a[data-id="' + sec.id + '"]');
      if (a) {
        a.querySelector(".af-n").textContent = n;
        a.classList.toggle("empty", n === 0);
      }
    });
    none.hidden = shown !== 0;
    shownEl.textContent = (term || filter !== "all") ? (shown + " / " + total) : "";
    highlight(term, visible);
    if (scroll) {
      var top = document.querySelector(".af-body").getBoundingClientRect().top + window.scrollY - 140;
      if (window.scrollY > top) window.scrollTo({ top: top, behavior: "instant" });
    }
  }

  q.addEventListener("input", function () { apply(true); });
  [].slice.call(document.querySelectorAll(".af-chip")).forEach(function (b) {
    b.addEventListener("click", function () {
      filter = b.dataset.f;
      document.querySelectorAll(".af-chip").forEach(function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      apply(true);
    });
  });

  // Sommaire : rubrique en cours.
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) { a.classList.toggle("on", a.dataset.id === e.target.id); });
      });
    }, { rootMargin: "-150px 0px -65% 0px" });
    sections.forEach(function (s) { io.observe(s); });
  }

  // Champ prérempli par le navigateur (retour arrière) : appliquer tout de suite.
  if (q.value) apply(false);
})();
