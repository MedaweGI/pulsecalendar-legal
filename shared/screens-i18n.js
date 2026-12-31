/* Screenshots par langue — swap les <img class="screen-photo"> (téléphone) ET les
   <img class="dev-mac"/"dev-ipad"> (showcase MacBook/iPad) vers
   assets/screens/<lang>/<nom>.png selon la langue courante, repli anglais (racine).
   IMPORTANT : le sélecteur appelle le `apply` INTERNE (via setLang, une closure),
   PAS window.PCI18n.apply — donc hooker apply ne marche pas au changement de langue.
   On DÉTECTE le changement par POLLING de PCI18n.current (fiable, quel que soit le
   déclencheur). CSP-safe (fichier externe). */
(function () {
  // Langues qui ont leurs captures TÉLÉPHONE (en-US = captures °F). 08/12/2026 : 24 langues ajoutées,
  // les appareils de la vitrine ont suivi le 26/12/2026.
  var LANGS = { fr:1, de:1, es:1, ja:1, ko:1, ar:1, ru:1, "zh-Hans":1, "en-US":1,
                it:1, "pt-BR":1, "pt-PT":1, tr:1, el:1, vi:1, nl:1, pl:1, sv:1, da:1, nb:1, fi:1, cs:1, sk:1,
                hu:1, ro:1, hr:1, uk:1, ca:1, he:1, hi:1, th:1, id:1, ms:1, "zh-Hant":1 };
  // Langues qui ont aussi les images des APPAREILS (ipad-device, iphone-device, macbook-device, duo-device).
  // 26/12/2026 : les 34 langues, thème Blanc et Encre, Mac = Lieux et iPad = Semaine.
  var DEV_LANGS = {}; for (var k in LANGS) if (k !== "en-US") DEV_LANGS[k] = 1;
  var V = 19;  // version de cache des captures téléphone — v13 (05/12/2026) : thème Noir et Blanc, 10 jeux de langues
  var DV = 9;  // version de cache des images device (ipad-device / iphone-device) — v4 : WebP transparents
  var MACV = 12; // v7 (01/12/2026) : macbook-device en WebP (mêmes captures que les PNG v6 du 21/11, 6 fois plus léger)
  var DUOV = 6; // version de cache de duo-device (iPhone Duo déplié)
  // Version propre à UNE capture localisée, quand elle seule a été refaite (la racine anglaise suit aussi depuis le 17/12/2026).
  // brain 16 (08/12/2026) : écran Brain des 25 langues refait de jour.
  // assistant, brain, trajet et worldsync 17 (24/12/2026) : écrans de la 2.5.0.
  // lieux et widgetsdec 17 (17/12/2026) : sans fond gris.
  var PV = { lieux: 19, widgetsdec: 18,
             bookingpage: 2, bookingdone: 2, bookingnotif: 2, bookingtrip: 2 };   // Pulse Booking (20/12/2026 ; anglais refait le 31/12)

  // Site sombre (31/12/2026) : captures « Noir Absolu · Rouge », fichiers <nom>-dark. Une capture n'est ici que
  // lorsque sa version sombre existe dans la langue ; sinon le site garde la claire.
  var DARK = { "ipad-device": 1, "iphone-device": 1, "macbook-device": 1, "duo-device": 1,
               analyse: 1, askpulse: 1, assistant: 1, brain: 1, bridge: 1, doodle: 1, liste: 1, month: 1, places: 1,
               quickactions: 1, resto: 1, rhythm: 1, suivi: 1, trajet: 1, worldsync: 1 }, DARK_LANGS = { fr: 1, en: 1, "en-US": 1 };
  // Version sombre en anglais seulement : ailleurs, le site sombre garde l'image claire de la langue.
  var DARK_EN = { lieux: 1, widgetsdec: 1, bookingpage: 1, bookingdone: 1, bookingnotif: 1, bookingtrip: 1 };
  function dark(name, lang) {
    var l = LANGS[lang] ? lang : "en", ok = DARK_EN[name] ? l === "en" || l === "en-US" : DARK[name] && DARK_LANGS[l];
    return ok && document.documentElement.getAttribute("data-theme") !== "light" ? "-dark" : "";
  }

  var started = false;   // i18n.js a fini de se mettre dans la langue voulue au chargement
  function curLang() {
    // Avant l'init de i18n.js, PCI18n.current vaut encore « fr » : la langue voulue
    // est déjà connue par i18n-boot.js.
    // Ce repli ne vaut que pendant le démarrage : une fois i18n.js arrivé à la langue voulue, on suit
    // PCI18n.current (avant le 08/12/2026, repasser au français gardait les captures de la langue de départ).
    var p = window.PCI18n, w = window.PC_I18N_WANTED;
    if (p && p.current) {
      if (!w || p.current !== "fr" || w === "fr") started = true;
      if (started) return p.current;
    }
    if (w) return w;
    try { return localStorage.getItem("pc_lang") || "en"; } catch (e) { return "en"; }
  }

  // swap générique : list = NodeList d'<img>, re = regex capturant le <nom>, ver = version cache.
  // Une <img> sans src mais avec data-scr (vitrine des appareils de l'accueil, 01/12/2026) reçoit
  // directement l'image de la bonne langue : un seul téléchargement au lieu de deux.
  function swapList(list, re, ver, lang, ext, langs, per) {
    ext = ext || "webp"; langs = langs || LANGS; per = per || {};
    for (var i = 0; i < list.length; i++) {
      var img = list[i];
      var m = (img.getAttribute("src") || img.getAttribute("data-scr") || "").match(re);
      if (!m) continue;
      var name = m[1];
      var suf = dark(name, lang);
      var root = "/assets/screens/" + name + suf + "." + ext + "?v=" + (per[name] || ver);
      var useLang = !!langs[lang] && img.getAttribute("data-scr-fb") !== "1";
      var want = useLang ? ("/assets/screens/" + lang + "/" + name + suf + "." + ext + "?v=" + (per[name] || ver)) : root;
      if (useLang) {
        (function (im, rt) {                       // repli anglais une fois si la loc échoue
          im.onerror = function () {
            im.onerror = null; im.setAttribute("data-scr-fb", "1");
            if (im.getAttribute("src") !== rt) im.setAttribute("src", rt);
          };
        })(img, root);
      } else { img.onerror = null; }
      if (img.getAttribute("src") !== want) img.setAttribute("src", want);
    }
  }

  function swap() {
    var lang = curLang();
    // assets/screens/en-US/ n'a que les captures téléphone (°F), pas les appareils : en-US prend
    // directement la version de base pour ceux-ci (avant : quatre 404 puis repli, 01/12/2026).
    var devLang = lang === "en-US" ? "en" : lang;
    swapList(document.querySelectorAll("img.screen-photo"),
             /screens\/(?:[a-zA-Z-]+\/)?([a-z]+)(?:-dark)?\.(?:webp|jpg)/, V, lang, "jpg", LANGS, PV);
    // Appareils dans leurs cadres, sans fond (Lieux et widgets, 17/12/2026) : WebP, dans toutes les langues.
    swapList(document.querySelectorAll("img.screen-alpha"),
             /screens\/(?:[a-zA-Z-]+\/)?([a-z]+)(?:-dark)?\.webp/, V, lang, "webp", LANGS, PV);
    // Badge App Store : français pour le français, anglais pour toutes les autres langues
    // (avant : script dans la page, bloqué par la politique de sécurité, le badge restait en français).
    var badges = document.querySelectorAll("img.as-badge"), fr = lang.slice(0, 2) === "fr";
    for (var b = 0; b < badges.length; b++) {
      var bs = badges[b].getAttribute(fr ? "data-fr" : "data-en");
      if (bs && badges[b].getAttribute("src") !== bs) badges[b].setAttribute("src", bs);
    }
    swapList(document.querySelectorAll("img.dev-ipad, img.dev-iphone"),
             /screens\/(?:[a-zA-Z-]+\/)?((?:ipad|iphone)-device)(?:-dark)?\.webp/,DV, devLang, "webp", DEV_LANGS);
    swapList(document.querySelectorAll("img.dev-mac"),                 // MacBook : WebP plein écran
             /screens\/(?:[a-zA-Z-]+\/)?(macbook-device)(?:-dark)?\.(?:webp|png)/, MACV, devLang, "webp", DEV_LANGS);
    swapList(document.querySelectorAll("img.dev-duo"),            // iPhone Duo (10/2026)
             /screens\/(?:[a-zA-Z-]+\/)?(duo-device)(?:-dark)?\.webp/, DUOV, devLang, "webp", DEV_LANGS);
  }

  // Chemin INITIAL d'une capture téléphone, déjà dans la langue du visiteur : évite de
  // télécharger la version anglaise puis la version localisée (24/11/2026).
  window.PCScreenSrc = function (name) {
    var lang = curLang();
    var suf = dark(name, lang);
    return LANGS[lang] ? "/assets/screens/" + lang + "/" + name + suf + ".jpg?v=" + (PV[name] || V)
                       : "/assets/screens/" + name + suf + ".jpg?v=" + (PV[name] || V);
  };

  var lastLang = " ";
  function poll() {
    var lang = curLang(), etat = lang + " " + document.documentElement.getAttribute("data-theme");
    if (etat !== lastLang) {
      lastLang = etat;
      // reset les repli-flags pour re-tenter la nouvelle langue
      var fb = document.querySelectorAll('img[data-scr-fb]');
      for (var i = 0; i < fb.length; i++) fb[i].removeAttribute("data-scr-fb");
      swap();
    }
  }

  // 1) retries au chargement (les <img> React arrivent après le 1er tick)
  var n = 0, iv = setInterval(function () { swap(); if (++n > 20) clearInterval(iv); }, 250);
  // 2) détection persistante du changement de langue (léger : ne swap que si changement)
  setInterval(poll, 350);
  new MutationObserver(poll).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  if (document.readyState !== "loading") swap();
  else document.addEventListener("DOMContentLoaded", swap);
})();
