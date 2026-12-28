// Retour de la connexion Zoom : Zoom n'accepte qu'une adresse https, cette page rend la main à l'app.
// Rien n'est gardé ni envoyé : le code passe de l'adresse à l'app, et ne sert qu'à l'appareil qui l'a demandé.
(() => {
  'use strict';
  const OPEN = {
 "ar": "فتح في Pulse",
 "ca": "Obre a Pulse",
 "cs": "Otevřít v Pulse",
 "da": "Åbn i Pulse",
 "de": "In Pulse öffnen",
 "el": "Άνοιγμα στο Pulse",
 "en": "Open in Pulse",
 "es": "Abrir en Pulse",
 "fi": "Avaa Pulsessa",
 "fr": "Ouvrir dans Pulse",
 "he": "פתיחה ב-Pulse",
 "hi": "Pulse में खोलें",
 "hr": "Otvori u Pulseu",
 "hu": "Megnyitás a Pulse-ban",
 "id": "Buka di Pulse",
 "it": "Apri in Pulse",
 "ja": "Pulseで開く",
 "ko": "Pulse에서 열기",
 "ms": "Buka dalam Pulse",
 "nb": "Åpne i Pulse",
 "nl": "Open in Pulse",
 "pl": "Otwórz w Pulse",
 "pt-BR": "Abrir no Pulse",
 "pt-PT": "Abrir no Pulse",
 "ro": "Deschide în Pulse",
 "ru": "Открыть в Pulse",
 "sk": "Otvoriť v Pulse",
 "sv": "Öppna i Pulse",
 "th": "เปิดใน Pulse",
 "tr": "Pulse'ta aç",
 "uk": "Відкрити в Pulse",
 "vi": "Mở trong Pulse",
 "zh-Hans": "在 Pulse 中打开",
 "zh-Hant": "在 Pulse 中打開"
};
  const from = new URLSearchParams(location.search);
  const to = new URLSearchParams();
  for (const k of ['code', 'state', 'error']) if (from.has(k)) to.set(k, from.get(k));
  const pick = () => {
    for (const raw of navigator.languages || [navigator.language || 'en']) {
      const l = raw.toLowerCase();
      if (l.startsWith('zh')) return /hant|tw|hk|mo/.test(l) ? 'zh-Hant' : 'zh-Hans';
      if (l.startsWith('pt')) return l === 'pt-br' || l === 'pt' ? 'pt-BR' : 'pt-PT';
      const s = { no: 'nb', nn: 'nb', iw: 'he', in: 'id' }[l.split('-')[0]] || l.split('-')[0];
      if (OPEN[s]) return s;
    }
    return 'en';
  };
  const lang = pick(), a = document.getElementById('open');
  document.documentElement.lang = lang;
  if (lang === 'ar' || lang === 'he') document.documentElement.dir = 'rtl';
  a.textContent = OPEN[lang];
  if (!to.has('state')) { a.href = 'https://pulsecalendar.app/'; a.textContent = 'Pulse Calendar'; return; }
  a.href = 'pulse://zoom?' + to;
  history.replaceState(null, '', '/zoom/');
  location.replace(a.href);
})();
