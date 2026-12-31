// Capture dans la langue du visiteur dès le premier rendu (i18n-boot.js a fixé PC_I18N_WANTED) :
// plus de double téléchargement anglais puis langue (24/11/2026). Mêmes langues que screens-i18n.js
// et que le préchargement de i18n-boot.js (à changer ensemble, ?v= compris).
var PCSrc = function (n) {
  var L = { fr: 1, de: 1, es: 1, ja: 1, ko: 1, ar: 1, ru: 1, "zh-Hans": 1, "en-US": 1,
            it: 1, "pt-BR": 1, "pt-PT": 1, tr: 1, el: 1, vi: 1, nl: 1, pl: 1, sv: 1, da: 1, nb: 1, fi: 1, cs: 1, sk: 1,
            hu: 1, ro: 1, hr: 1, uk: 1, ca: 1, he: 1, hi: 1, th: 1, id: 1, ms: 1, "zh-Hant": 1 };
  // Site sombre : <nom>-dark.jpg, dans les langues qui l'ont (= DARK_LANGS de screens-i18n.js).
  var l = window.PC_I18N_WANTED, D = { fr: 1, en: 1, "en-US": 1 };
  var dark = D[L[l] ? l : "en"] && document.documentElement.getAttribute("data-theme") !== "light" ? "-dark" : "";
  return (L[l] ? "/assets/screens/" + l + "/" : "/assets/screens/") + n + dark + ".jpg?v=19";
};
function PhoneFrame({ children }) {
  return /* @__PURE__ */ React.createElement("div", { className: "iphone" }, /* @__PURE__ */ React.createElement("div", { className: "iphone-buttons-left" }), /* @__PURE__ */ React.createElement("div", { className: "iphone-volume2" }), /* @__PURE__ */ React.createElement("div", { className: "iphone-buttons-right" }), /* @__PURE__ */ React.createElement("div", { className: "iphone-screen" }, /* @__PURE__ */ React.createElement("div", { className: "iphone-notch" }), children));
}
// fetchpriority \u00ab high \u00bb (01/12/2026) : c'est la plus grande image du haut de page. M\u00eame URL
// que le pr\u00e9chargement lanc\u00e9 par i18n-boot.js (data-hero="month"), donc d\u00e9j\u00e0 en route.
function HeroPhone() {
  return /* @__PURE__ */ React.createElement(PhoneFrame, null, /* @__PURE__ */ React.createElement("img", { className: "screen-photo", src: PCSrc("month"), alt: "Pulse Calendar \u2014 vue Mois en Liquid Glass", fetchpriority: "high" }));
}
const SCROLLY_STEPS = [
  {
    num: "01",
    eyebrow: "Calendrier \xB7 iOS 26",
    title: "Tous tes calendriers, repens\xE9s en Liquid Glass.",
    desc: "Connecte iCloud, Google, Outlook, Exchange et CalDAV. Pulse Calendar fusionne tout dans des vues fluides (Jour, 3 jours, Semaine, Mois, Ann\xE9e, Liste), habill\xE9es du nouveau design Liquid Glass d'iOS 26.",
    bullets: [
      "Cr\xE9ation en langage naturel (\xAB d\xE9jeuner avec Marc demain 13h \xBB)",
      "D\xE9tection auto des conflits",
      "Jours f\xE9ri\xE9s de 48 pays, cong\xE9s scolaires de 25 pays",
      "Ne d\xE9place jamais tes matchs en direct ni ce que tu regardes \xE0 la t\xE9l\xE9"
    ],
    img: PCSrc("month")
  },
  {
    num: "02",
    eyebrow: "Ask Pulse \xB7 avec l'IA d'Apple",
    title: "Parle \xE0 ton agenda. Il te r\xE9pond.",
    desc: "Pose une question \xE0 ton planning en langage naturel \u2014 \xAB trouve-moi 2 h cette semaine \xBB, \xAB quand suis-je libre avec L\xE9a ? \xBB. Tout passe par l'IA d'Apple, sur ton iPhone ou sur Private Cloud Compute, sans rien conserver.",
    bullets: [
      "Questions en langage naturel",
      "R\xE9ponses instantan\xE9es, cr\xE9neaux concrets",
      "100 % local, aucune donn\xE9e envoy\xE9e",
      "Nouveau dans la 2.0"
    ],
    img: PCSrc("askpulse")
  },
  {
    num: "03",
    eyebrow: "Ton Rythme \xB7 Sant\xE9",
    title: "Vois l'intensit\xE9 de tes journ\xE9es.",
    desc: "\xC0 partir de tes donn\xE9es Sant\xE9 (HealthKit), Pulse met ton rythme en regard de ton agenda : journ\xE9es intenses, variations d'\xE9nergie, r\xE9cup\xE9ration. Une lecture, jamais un diagnostic.",
    bullets: [
      "Intensit\xE9 de chaque journ\xE9e",
      "Rythme mis en regard de l'agenda",
      "Observationnel \u2014 jamais m\xE9dical",
      "Donn\xE9es Sant\xE9, sur l'appareil"
    ],
    img: PCSrc("rhythm")
  },
  {
    num: "04",
    eyebrow: "Pulse Score",
    title: "Un score quotidien qui te tire vers le haut.",
    desc: "Au c\u0153ur de Pulse : un score quotidien pour battre la procrastination. Suivi des habitudes, d\xE9fis hebdomadaires, streaks et 12 semaines d'\xE9volution. Day Battery sur l'\xE9cran de verrouillage.",
    bullets: [
      "D\xE9tection auto des habitudes",
      "D\xE9fis hebdomadaires avec XP",
      "Streaks + 12 semaines d'\xE9volution",
      "Widget Day Battery sur lock screen"
    ],
    img: PCSrc("suivi")
  }
];
const GALLERY_FEATURES = [
  {
    eyebrow: "Ask Pulse",
    title: "Un assistant qui connaît ton agenda.",
    desc: "Demande-lui d'organiser ou de décaler. Il regarde aussi tes rappels, tes notes et tes contacts, puis te montre son plan. Rien ne change avant ton accord.",
    note: "Il faut un appareil compatible avec Apple Intelligence.",
    img: PCSrc("assistant")
  },
  {
    eyebrow: "Lieux",
    title: "Tes lieux sur une carte.",
    desc: "Les adresses de tes rendez-vous passés se posent sur une carte, avec leur nom. Analyse : plus un rond est gros, plus tu y vas. Touche-le pour en savoir plus.",
    img: PCSrc("places")
  },
  {
    eyebrow: "Pulse World Sync",
    title: "La bonne heure pour tout le monde.",
    desc: "Ajoute les villes des participants. Pulse montre l'heure de chacun et te propose les créneaux qui tombent dans leur journée de travail.",
    img: PCSrc("worldsync")
  },
  {
    eyebrow: "Organisateur de ponts",
    title: "Optimise tes cong\xE9s.",
    desc: "Rep\xE8re les meilleurs ponts par pays et te dit combien poser : \xAB 1 jour pos\xE9 = 4 jours off \xBB. Les vacances scolaires sont d\xE9j\xE0 charg\xE9es.",
    img: PCSrc("bridge")
  },
  {
    eyebrow: "Pulse Brain \xB7 on-device",
    title: "Ta journée se range devant toi.",
    desc: "Il te montre ce qui coince et une place pour chaque chose. Dis-lui comment tu vas, et il refait ta journée.",
    img: PCSrc("brain")
  },
  {
    eyebrow: "Trajet auto",
    title: "Calcule ton trajet.",
    desc: "Voiture, transports, marche compar\xE9s. Notif \xAB Pars maintenant \xBB au bon moment, avec le trafic en temps r\xE9el.",
    img: PCSrc("trajet")
  },
  {
    eyebrow: "Resto int\xE9gr\xE9",
    title: "R\xE9serve sans quitter l'app.",
    desc: "Recherche resto + appel direct en 1 tap depuis la fiche \xE9v\xE9nement. L'adresse alimente automatiquement le trajet.",
    img: PCSrc("resto")
  },
  {
    eyebrow: "Doodle int\xE9gr\xE9",
    title: "Trouve un cr\xE9neau. \xC0 plusieurs.",
    desc: "Appui long sur le \xAB + \xBB : sondage de dispos par lien. La confirmation cr\xE9e l'\xE9v\xE9nement pour tout le monde.",
    img: PCSrc("doodle")
  },
  {
    eyebrow: "Analyses",
    title: "Comprends ton temps.",
    desc: "Donut par cat\xE9gorie, heatmap de ta semaine type, top des personnes. \xAB Tes vendredis sont surcharg\xE9s \xBB.",
    img: PCSrc("analyse")
  },
  {
    eyebrow: "Actions rapides",
    title: "Ajoute, demande, planifie.",
    desc: "Appui long sur le \xAB + \xBB : ajout express, Ask Pulse, Doodle, partage de dispos. Tout part du m\xEAme bouton.",
    img: PCSrc("quickactions")
  }
];
function Scrollytelling() {
  const [activeIdx, setActiveIdx] = React.useState(0);
  const stepRefs = React.useRef([]);
  React.useEffect(() => {
    const obs = new IntersectionObserver((entries) => {
      let best = null;
      entries.forEach((e) => {
        if (e.isIntersecting && (!best || e.intersectionRatio > best.intersectionRatio)) best = e;
      });
      if (best) setActiveIdx(parseInt(best.target.dataset.idx, 10));
    }, { threshold: [0.3, 0.5, 0.7], rootMargin: "-30% 0px -30% 0px" });
    stepRefs.current.forEach((el) => el && obs.observe(el));
    return () => obs.disconnect();
  }, []);
  return /* @__PURE__ */ React.createElement("div", { className: "scrolly-wrap" }, /* @__PURE__ */ React.createElement("div", { className: "scrolly-grid" }, /* @__PURE__ */ React.createElement("div", { className: "scrolly-text-col" }, SCROLLY_STEPS.map((step, i) => /* @__PURE__ */ React.createElement(
    "div",
    {
      key: i,
      ref: (el) => stepRefs.current[i] = el,
      "data-idx": i,
      className: "scrolly-step",
      style: { opacity: activeIdx === i ? 1 : 0.35, transition: "opacity 0.6s" }
    },
    /* @__PURE__ */ React.createElement("div", { className: "step-num" }, step.num, " \xB7 ", step.eyebrow),
    /* @__PURE__ */ React.createElement("h3", null, step.title),
    /* @__PURE__ */ React.createElement("p", null, step.desc),
    /* @__PURE__ */ React.createElement("ul", null, step.bullets.map((b, j) => /* @__PURE__ */ React.createElement("li", { key: j }, b)))
  ))), /* @__PURE__ */ React.createElement("div", { className: "scrolly-phone-col" }, /* @__PURE__ */ React.createElement("div", { className: "scrolly-phone-stage" }, /* @__PURE__ */ React.createElement("div", { style: {
    position: "absolute",
    inset: "-15%",
    background: "radial-gradient(50% 50% at 50% 50%, rgba(134,134,139,0.35), transparent 70%)",
    filter: "blur(40px)",
    pointerEvents: "none"
  } }), /* @__PURE__ */ React.createElement("div", { style: { position: "relative", zIndex: 1 } }, /* @__PURE__ */ React.createElement(PhoneFrame, null, SCROLLY_STEPS.map((step, i) => /* @__PURE__ */ React.createElement(
    "div",
    {
      key: i,
      style: {
        position: "absolute",
        inset: 0,
        opacity: i === activeIdx ? 1 : 0,
        transition: "opacity 0.5s ease",
        pointerEvents: i === activeIdx ? "auto" : "none"
      }
    },
    /* @__PURE__ */ React.createElement("img", { className: "screen-photo", src: step.img, alt: step.eyebrow, loading: "lazy" })
  ))))))));
}
function FeatureGallery() {
  return /* @__PURE__ */ React.createElement("div", { className: "gallery-wrap" }, /* @__PURE__ */ React.createElement("div", { className: "gallery-track" }, GALLERY_FEATURES.map((feat, i) => /* @__PURE__ */ React.createElement("div", { className: "gallery-card", key: i }, /* @__PURE__ */ React.createElement("div", { className: "gallery-phone-wrap" }, /* @__PURE__ */ React.createElement(PhoneFrame, null, /* @__PURE__ */ React.createElement("img", { className: "screen-photo", src: feat.img, alt: feat.eyebrow, loading: "lazy" }))), /* @__PURE__ */ React.createElement("div", { className: "gallery-meta" }, /* @__PURE__ */ React.createElement("div", { className: "gallery-eyebrow" }, feat.eyebrow), /* @__PURE__ */ React.createElement("h4", null, feat.title), /* @__PURE__ */ React.createElement("p", null, feat.desc), feat.note && /* @__PURE__ */ React.createElement("p", { className: "gallery-note" }, feat.note))))));
}
window.PhoneFrame = PhoneFrame;
window.HeroPhone = HeroPhone;
window.Scrollytelling = Scrollytelling;
window.FeatureGallery = FeatureGallery;
