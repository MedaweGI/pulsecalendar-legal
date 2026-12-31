// iPhone frame + scrollytelling + galerie — vraies captures (thème laiton)

function PhoneFrame({ children }) {
  return (
    <div className="iphone">
      <div className="iphone-buttons-left"></div>
      <div className="iphone-volume2"></div>
      <div className="iphone-buttons-right"></div>
      <div className="iphone-screen">
        <div className="iphone-notch"></div>
        {children}
      </div>
    </div>
  );
}

function HeroPhone() {
  return (
    <PhoneFrame>
      <img className="screen-photo" src="/assets/screens/month.jpg?v=18" alt="Pulse Calendar — vue Mois en Liquid Glass" />
    </PhoneFrame>
  );
}

// === SCROLLYTELLING — 4 piliers 2.0 ===
const SCROLLY_STEPS = [
  {
    num: '01',
    eyebrow: 'Calendrier · iOS 26',
    title: 'Tous tes calendriers, repensés en Liquid Glass.',
    desc: 'Connecte iCloud, Google, Outlook, Exchange et CalDAV. Pulse Calendar fusionne tout dans des vues fluides (Jour, 3 jours, Semaine, Mois, Année, Liste), habillées du nouveau design Liquid Glass d\'iOS 26.',
    bullets: [
      'Création en langage naturel (« déjeuner avec Marc demain 13h »)',
      'Détection auto des conflits',
      'Jours fériés de 48 pays, congés scolaires de 25 pays',
      'Ne déplace jamais tes matchs en direct ni ce que tu regardes à la télé',
    ],
    img: '/assets/screens/month.jpg?v=18',
  },
  {
    num: '02',
    eyebrow: 'Ask Pulse · avec l\'IA d\'Apple',
    title: 'Parle à ton agenda. Il te répond.',
    desc: 'Pose une question à ton planning en langage naturel — « trouve-moi 2 h cette semaine », « quand suis-je libre avec Léa ? ». Tout passe par l\'IA d\'Apple, sur ton iPhone ou sur Private Cloud Compute, sans rien conserver.',
    bullets: [
      'Questions en langage naturel',
      'Réponses instantanées, créneaux concrets',
      '100 % local, aucune donnée envoyée',
      'Nouveau dans la 2.0',
    ],
    img: '/assets/screens/askpulse.jpg?v=18',
  },
  {
    num: '03',
    eyebrow: 'Ton Rythme · Santé',
    title: 'Vois l\'intensité de tes journées.',
    desc: 'À partir de tes données Santé (HealthKit), Pulse met ton rythme en regard de ton agenda : journées intenses, variations d\'énergie, récupération. Une lecture, jamais un diagnostic.',
    bullets: [
      'Intensité de chaque journée',
      'Rythme mis en regard de l\'agenda',
      'Observationnel — jamais médical',
      'Données Santé, sur l\'appareil',
    ],
    img: '/assets/screens/rhythm.jpg?v=18',
  },
  {
    num: '04',
    eyebrow: 'Pulse Score',
    title: 'Un score quotidien qui te tire vers le haut.',
    desc: 'Au cœur de Pulse : un score quotidien pour battre la procrastination. Suivi des habitudes, défis hebdomadaires, streaks et 12 semaines d\'évolution. Day Battery sur l\'écran de verrouillage.',
    bullets: [
      'Détection auto des habitudes',
      'Défis hebdomadaires avec XP',
      'Streaks + 12 semaines d\'évolution',
      'Widget Day Battery sur lock screen',
    ],
    img: '/assets/screens/suivi.jpg?v=18',
  },
];

// === GALERIE — features secondaires (vraies captures laiton) ===
const GALLERY_FEATURES = [
  {
    eyebrow: "Ask Pulse",
    title: "Un assistant qui connaît ton agenda.",
    desc: "Demande-lui d'organiser ou de décaler. Il regarde aussi tes rappels, tes notes et tes contacts, puis te montre son plan. Rien ne change avant ton accord.",
    note: "Il faut un appareil compatible avec Apple Intelligence.",
    img: '/assets/screens/assistant.jpg?v=17'
  },
  {
    eyebrow: 'Lieux',
    title: 'Tes lieux sur une carte.',
    desc: 'Les adresses de tes rendez-vous passés se posent sur une carte, avec leur nom. Analyse : plus un rond est gros, plus tu y vas. Touche-le pour en savoir plus.',
    img: '/assets/screens/places.jpg?v=18',
  },
  {
    eyebrow: 'Pulse World Sync',
    title: 'La bonne heure pour tout le monde.',
    desc: 'Ajoute les villes des participants. Pulse montre l\'heure de chacun et te propose les créneaux qui tombent dans leur journée de travail.',
    img: '/assets/screens/worldsync.jpg?v=17'
  },
  {
    eyebrow: 'Organisateur de ponts',
    title: 'Optimise tes congés.',
    desc: 'Repère les meilleurs ponts par pays et te dit combien poser : « 1 jour posé = 4 jours off ». Les vacances scolaires sont déjà chargées.',
    img: '/assets/screens/bridge.jpg?v=18',
  },
  {
    eyebrow: 'Pulse Brain · on-device',
    title: 'Ta journée se range devant toi.',
    desc: "Il te montre ce qui coince et une place pour chaque chose. Dis-lui comment tu vas, et il refait ta journée.",
    img: '/assets/screens/brain.jpg?v=17',
  },
  {
    eyebrow: 'Trajet auto',
    title: 'Calcule ton trajet.',
    desc: 'Voiture, transports, marche comparés. Notif « Pars maintenant » au bon moment, avec le trafic en temps réel.',
    img: '/assets/screens/trajet.jpg?v=17',
  },
  {
    eyebrow: 'Resto intégré',
    title: 'Réserve sans quitter l\'app.',
    desc: 'Recherche resto + appel direct en 1 tap depuis la fiche événement. L\'adresse alimente automatiquement le trajet.',
    img: '/assets/screens/resto.jpg?v=15',
  },
  {
    eyebrow: 'Doodle intégré',
    title: 'Trouve un créneau. À plusieurs.',
    desc: 'Appui long sur le « + » : sondage de dispos par lien. La confirmation crée l\'événement pour tout le monde.',
    img: '/assets/screens/doodle.jpg?v=15',
  },
  {
    eyebrow: 'Analyses',
    title: 'Comprends ton temps.',
    desc: 'Donut par catégorie, heatmap de ta semaine type, top des personnes. « Tes vendredis sont surchargés ».',
    img: '/assets/screens/analyse.jpg?v=18',
  },
  {
    eyebrow: 'Actions rapides',
    title: 'Ajoute, demande, planifie.',
    desc: 'Appui long sur le « + » : ajout express, Ask Pulse, Doodle, partage de dispos. Tout part du même bouton.',
    img: '/assets/screens/quickactions.jpg?v=18',
  },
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
    }, { threshold: [0.3, 0.5, 0.7], rootMargin: '-30% 0px -30% 0px' });
    stepRefs.current.forEach((el) => el && obs.observe(el));
    return () => obs.disconnect();
  }, []);

  return (
    <div className="scrolly-wrap">
      <div className="scrolly-grid">
        <div className="scrolly-text-col">
          {SCROLLY_STEPS.map((step, i) => (
            <div
              key={i}
              ref={(el) => stepRefs.current[i] = el}
              data-idx={i}
              className="scrolly-step"
              style={{ opacity: activeIdx === i ? 1 : 0.35, transition: 'opacity 0.6s' }}
            >
              <div className="step-num">{step.num} · {step.eyebrow}</div>
              <h3>{step.title}</h3>
              <p>{step.desc}</p>
              <ul>{step.bullets.map((b, j) => <li key={j}>{b}</li>)}</ul>
            </div>
          ))}
        </div>
        <div className="scrolly-phone-col">
          <div className="scrolly-phone-stage">
            <div style={{
              position: 'absolute', inset: '-15%',
              background: 'radial-gradient(50% 50% at 50% 50%, rgba(134,134,139,0.35), transparent 70%)',
              filter: 'blur(40px)', pointerEvents: 'none',
            }}/>
            <div style={{ position: 'relative', zIndex: 1 }}>
              <PhoneFrame>
                {SCROLLY_STEPS.map((step, i) => (
                  <div
                    key={i}
                    style={{
                      position: 'absolute', inset: 0,
                      opacity: i === activeIdx ? 1 : 0,
                      transition: 'opacity 0.5s ease',
                      pointerEvents: i === activeIdx ? 'auto' : 'none',
                    }}
                  >
                    <img className="screen-photo" src={step.img} alt={step.eyebrow} loading="lazy" />
                  </div>
                ))}
              </PhoneFrame>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function FeatureGallery() {
  return (
    <div className="gallery-wrap">
      <div className="gallery-track">
        {GALLERY_FEATURES.map((feat, i) => (
          <div className="gallery-card" key={i}>
            <div className="gallery-phone-wrap">
              <PhoneFrame>
                <img className="screen-photo" src={feat.img} alt={feat.eyebrow} loading="lazy" />
              </PhoneFrame>
            </div>
            <div className="gallery-meta">
              <div className="gallery-eyebrow">{feat.eyebrow}</div>
              <h4>{feat.title}</h4>
              <p>{feat.desc}</p>
              {feat.note && <p className="gallery-note">{feat.note}</p>}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

window.PhoneFrame = PhoneFrame;
window.HeroPhone = HeroPhone;
window.Scrollytelling = Scrollytelling;
window.FeatureGallery = FeatureGallery;
