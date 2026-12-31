/* Lance AU PLUS TÔT le téléchargement du dictionnaire de la langue du visiteur
   (shared/i18n/<langue>.js), en parallèle de la page. Le français est dans le HTML :
   rien à télécharger. (24/11/2026 : avant, les 34 langues, 1,2 Mo, pour tout le monde.)
   Même détection que detect() dans i18n.js ; DICT_V = même version que là-bas. */
(function () {
  var DICT_V = "42";
  var LANGS = ["fr","en","en-US","es","de","ja","ko","ar","ru","zh-Hans","it","pt-BR","pt-PT","tr","el","vi","nl","pl","sv","da","nb","fi","cs","sk","hu","ro","hr","uk","ca","he","hi","th","id","ms","zh-Hant"];
  function has(l) { return LANGS.indexOf(l) >= 0; }
  function detect() {
    try {
      var s = localStorage.getItem("pc_lang");
      if (s === "zh") s = "zh-Hans";
      if (s && has(s)) return s;
    } catch (e) {}
    try {
      var q = new URLSearchParams(location.search).get("lang");
      if (q && has(q)) return q;
    } catch (e) {}
    var navs = navigator.languages || [navigator.language || "fr"];
    for (var i = 0; i < navs.length; i++) {
      var full = String(navs[i] || "").toLowerCase(), base = full.split("-")[0];
      if (full === "en-us") return "en-US";
      if (base === "zh") return (/^zh-(hant|tw|hk|mo)/.test(full)) ? "zh-Hant" : "zh-Hans";
      if (base === "pt") return (full === "pt-pt") ? "pt-PT" : "pt-BR";
      if (base === "no" || base === "nn") return "nb";
      if (has(base)) return base;
    }
    return "fr";
  }
  var lang = detect();
  window.PC_I18N_WANTED = lang;
  var base = "shared/i18n/";
  try { var cs = document.currentScript && document.currentScript.src; if (cs) base = cs.replace(/i18n-boot\.js(\?.*)?$/, "i18n/"); } catch (e) {}
  var need = lang === "fr" ? [] : (lang === "en-US" ? ["en", "en-US"] : [lang]);
  for (var j = 0; j < need.length; j++) {
    var el = document.createElement("script");
    el.id = "pc-i18n-" + need[j];
    el.src = base + need[j] + ".js?v=" + DICT_V;
    el.async = true;
    document.head.appendChild(el);
  }
  // Capture du téléphone du haut de page (01/12/2026) : <script ... data-hero="month"> sur
  // l'accueil. On la précharge dès maintenant, dans la langue du visiteur, au lieu d'attendre
  // React. URL identique à PCSrc() de src/PhoneFrame.js (mêmes langues, même ?v=).
  try {
    var hero = document.currentScript && document.currentScript.getAttribute("data-hero");
    if (hero) {
      var SCR = { fr: 1, de: 1, es: 1, ja: 1, ko: 1, ar: 1, ru: 1, "zh-Hans": 1, "en-US": 1,
                  it: 1, "pt-BR": 1, "pt-PT": 1, tr: 1, el: 1, vi: 1, nl: 1, pl: 1, sv: 1, da: 1, nb: 1, fi: 1, cs: 1, sk: 1,
                  hu: 1, ro: 1, hr: 1, uk: 1, ca: 1, he: 1, hi: 1, th: 1, id: 1, ms: 1, "zh-Hant": 1 };  // = LANGS de screens-i18n.js
      var DK = { fr: 1, en: 1, "en-US": 1 };   // = DARK_LANGS de screens-i18n.js
      var dark = DK[SCR[lang] ? lang : "en"] && document.documentElement.getAttribute("data-theme") !== "light" ? "-dark" : "";
      var pl = document.createElement("link");
      pl.rel = "preload";
      pl.as = "image";
      pl.href = (SCR[lang] ? "/assets/screens/" + lang + "/" : "/assets/screens/") + hero + dark + ".jpg?v=19";
      pl.setAttribute("fetchpriority", "high");
      document.head.appendChild(pl);
    }
  } catch (e) {}
  // Police des drapeaux : seulement sous Windows (Apple et Android ont leurs drapeaux).
  try {
    var p = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    if (/win/i.test(p)) document.documentElement.classList.add("pc-win");
  } catch (e) {}
})();
