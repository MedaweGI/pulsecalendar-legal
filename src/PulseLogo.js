// Pulse Calendar logo — uses the official PNG v3 (detoured, transparent bg).
// User feedback : "il faur revoir l'icone… mettre celle la mais bien
// integré sans carré autour bien découpé et en plus gros". Le PNG v3
// est issu du banner officiel via rembg (background AI removal), donc
// l'icône 3D calendar + badge "1" est isolée sur fond transparent.
function PulseLogo({
  size = 36,
  withGlow = false,
  withBadge = true
}) {
  // v3 : 680x700 PNG transparent (icon + notif badge intégrés).
  // L'aspect ratio est 680/700 ≈ 0.971 — on garde la largeur effective
  // légèrement inférieure à la hauteur pour rendu correct.
  // 01/12/2026 : WebP 120 px (5 Ko) au lieu du PNG 256 px (44 Ko) — le logo n'est affiché
  // qu'en 40 px, 120 px suffit pour les écrans Retina ×3. Le PNG reste pour le JSON-LD.
  const src = "/assets/pulse-app-icon-v3-120.webp";
  const aspect = 1; // 02/12/2026 : vraie icône App Store, carrée (coins arrondis façon iPhone)
  return /*#__PURE__*/React.createElement("img", {
    src: src,
    alt: "Pulse Calendar",
    style: {
      width: size * aspect,
      height: size,
      objectFit: 'contain',
      filter: withGlow ? 'drop-shadow(0 12px 28px rgba(0,0,0,0.18))' : 'drop-shadow(0 2px 6px rgba(0,0,0,0.12))',
      display: 'block'
    }
  });
}
window.PulseLogo = PulseLogo;