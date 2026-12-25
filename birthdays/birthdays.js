// Liste d'anniversaires partagée depuis Pulse. Elle est écrite dans l'adresse après le « # » :
// cette partie n'est jamais envoyée au serveur, tout se lit ici, dans le navigateur.
// Même format que BirthdayPack.swift.
(() => {
  'use strict';
  // [titre, envoyé par, lien incomplet, bouton]
  const TEXTS = {
 "ar": [ "أعياد الميلاد", "من %@", "هذا الرابط غير مكتمل. اطلب إرساله مرة أخرى.", "فتح في Pulse" ],
 "ca": [ "Aniversaris", "Enviat per %@", "Aquest enllaç està incomplet. Demana que te'l tornin a enviar.", "Obre a Pulse" ],
 "cs": [ "Narozeniny", "Posílá %@", "Odkaz není úplný. Požádej o nové odeslání.", "Otevřít v Pulse" ],
 "da": [ "Fødselsdage", "Sendt af %@", "Linket er ikke komplet. Bed om at få det sendt igen.", "Åbn i Pulse" ],
 "de": [ "Geburtstage", "Gesendet von %@", "Der Link ist unvollständig. Bitte um erneutes Senden.", "In Pulse öffnen" ],
 "el": [ "Γενέθλια", "Από %@", "Ο σύνδεσμος δεν είναι πλήρης. Ζήτησε να σου τον ξαναστείλουν.", "Άνοιγμα στο Pulse" ],
 "en": [ "Birthdays", "Sent by %@", "This link is incomplete. Ask for it to be sent again.", "Open in Pulse" ],
 "es": [ "Cumpleaños", "Enviado por %@", "Este enlace está incompleto. Pide que te lo envíen de nuevo.", "Abrir en Pulse" ],
 "fi": [ "Syntymäpäivät", "Lähettäjä: %@", "Linkki on vajaa. Pyydä lähettämään se uudelleen.", "Avaa Pulsessa" ],
 "fr": [ "Anniversaires", "Envoyé par %@", "Ce lien est incomplet. Demande qu'on te le renvoie.", "Ouvrir dans Pulse" ],
 "he": [ "ימי הולדת", "נשלח מאת %@", "הקישור לא שלם. כדאי לבקש שישלחו אותו שוב.", "פתיחה ב-Pulse" ],
 "hi": [ "जन्मदिन", "%@ ने भेजा", "यह लिंक अधूरा है। इसे दोबारा भेजने को कहें।", "Pulse में खोलें" ],
 "hr": [ "Rođendani", "Šalje %@", "Poveznica nije potpuna. Zatraži da ti se ponovno pošalje.", "Otvori u Pulseu" ],
 "hu": [ "Születésnapok", "Küldte: %@", "A hivatkozás hiányos. Kérd, hogy küldjék el újra.", "Megnyitás a Pulse-ban" ],
 "id": [ "Ulang tahun", "Dikirim oleh %@", "Tautan ini tidak lengkap. Minta dikirim ulang.", "Buka di Pulse" ],
 "it": [ "Compleanni", "Inviato da %@", "Questo link è incompleto. Chiedi che te lo rimandino.", "Apri in Pulse" ],
 "ja": [ "誕生日", "%@さんから", "リンクが途中で切れています。もう一度送ってもらってください。", "Pulseで開く" ],
 "ko": [ "생일", "%@ 님이 보냄", "링크가 완전하지 않습니다. 다시 보내 달라고 요청하세요.", "Pulse에서 열기" ],
 "ms": [ "Hari jadi", "Dihantar oleh %@", "Pautan ini tidak lengkap. Minta ia dihantar semula.", "Buka dalam Pulse" ],
 "nb": [ "Bursdager", "Sendt av %@", "Lenken er ufullstendig. Be om å få den sendt på nytt.", "Åpne i Pulse" ],
 "nl": [ "Verjaardagen", "Verstuurd door %@", "Deze link is onvolledig. Vraag of die opnieuw wordt verstuurd.", "Open in Pulse" ],
 "pl": [ "Urodziny", "Wysyła %@", "Link jest niepełny. Poproś o ponowne wysłanie.", "Otwórz w Pulse" ],
 "pt-BR": [ "Aniversários", "Enviado por %@", "Este link está incompleto. Peça para enviarem de novo.", "Abrir no Pulse" ],
 "pt-PT": [ "Aniversários", "Enviado por %@", "Esta ligação está incompleta. Pede que ta enviem de novo.", "Abrir no Pulse" ],
 "ro": [ "Zile de naștere", "Trimis de %@", "Linkul este incomplet. Cere să ți se trimită din nou.", "Deschide în Pulse" ],
 "ru": [ "Дни рождения", "Отправитель: %@", "Ссылка неполная. Попроси отправить её ещё раз.", "Открыть в Pulse" ],
 "sk": [ "Narodeniny", "Posiela %@", "Odkaz nie je úplný. Požiadaj o nové odoslanie.", "Otvoriť v Pulse" ],
 "sv": [ "Födelsedagar", "Skickat av %@", "Länken är ofullständig. Be om att få den skickad igen.", "Öppna i Pulse" ],
 "th": [ "วันเกิด", "ส่งโดย %@", "ลิงก์นี้ไม่สมบูรณ์ ขอให้ส่งมาอีกครั้ง", "เปิดใน Pulse" ],
 "tr": [ "Doğum günleri", "Gönderen: %@", "Bu bağlantı eksik. Yeniden gönderilmesini iste.", "Pulse'ta aç" ],
 "uk": [ "Дні народження", "Надсилає %@", "Посилання неповне. Попроси надіслати його ще раз.", "Відкрити в Pulse" ],
 "vi": [ "Sinh nhật", "%@ đã gửi", "Liên kết này không đầy đủ. Hãy nhờ gửi lại.", "Mở trong Pulse" ],
 "zh-Hans": [ "生日", "来自 %@", "链接不完整，请让对方重新发送。", "在 Pulse 中打开" ],
 "zh-Hant": [ "生日", "來自 %@", "連結不完整，請對方重新傳送。", "在 Pulse 中打開" ]
};

  const pick = () => {
    for (const raw of navigator.languages || [navigator.language || 'en']) {
      const l = raw.toLowerCase();
      if (l.startsWith('zh')) return /hant|tw|hk|mo/.test(l) ? 'zh-Hant' : 'zh-Hans';
      if (l.startsWith('pt')) return l === 'pt-pt' ? 'pt-PT' : 'pt-BR';
      const b = l.split('-')[0], c = { no: 'nb', nn: 'nb', iw: 'he', in: 'id' }[b] || b;
      if (TEXTS[c]) return c;
    }
    return 'en';
  };
  const lang = pick(), [title, from, broken, open] = TEXTS[lang];
  const el = (tag, text, cls) => {
    const n = document.createElement(tag);
    if (text !== undefined) n.textContent = text;
    if (cls) n.className = cls;
    return n;
  };

  const read = async payload => {
    if (!payload || payload.length > 60000 || !/^[\w-]+$/.test(payload)) return null;
    const bytes = Uint8Array.from(atob(payload.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
    const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
    const lines = (await new Response(stream).text()).split('\n'), head = lines[0].split('\t');
    if (head[0] !== '1' || lines.length !== Number(head[1]) + 1 || lines.length > 1001) return null;
    const people = lines.slice(1).map(l => {
      const [md, year, name] = l.split('\t');
      return { m: Number(md.slice(0, 2)), d: Number(md.slice(2)), year, name };
    });
    return people.every(p => p.name && p.m >= 1 && p.m <= 12 && p.d >= 1 && p.d <= 31) ? { from: head[2], people } : null;
  };

  const show = async () => {
    const payload = location.hash.slice(1), main = document.getElementById('main'), bar = document.getElementById('bar');
    const canRead = 'DecompressionStream' in window;
    let list = null;
    try { list = canRead ? await read(payload) : null; } catch (e) { /* lien abîmé */ }
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'ar' || lang === 'he' ? 'rtl' : 'ltr';
    document.title = title + ' · Pulse Calendar';
    main.replaceChildren(el('h1', title));
    // Vieux navigateur : on ne peut pas lire la liste ici, Pulse le peut.
    if (!list && (canRead || !payload)) {
      main.append(el('p', broken, 'alert'));
      bar.hidden = true;
      return;
    }
    if (list) {
      if (list.from) main.append(el('p', from.replace('%@', list.from), 'from'));
      const month = new Intl.DateTimeFormat(lang, { month: 'long', timeZone: 'UTC' }), number = new Intl.NumberFormat(lang);
      for (let m = 1; m <= 12; m++) {
        const these = list.people.filter(p => p.m === m).sort((a, b) => a.d - b.d);
        if (!these.length) continue;
        const name = month.format(new Date(Date.UTC(2024, m - 1, 1))), ul = el('ul');
        main.append(el('h2', name.charAt(0).toLocaleUpperCase(lang) + name.slice(1)), ul);
        for (const p of these) {
          const li = el('li');
          li.append(el('b', number.format(p.d)), el('span', p.name));
          if (p.year) li.append(el('small', p.year));
          ul.append(li);
        }
      }
    }
    const a = document.getElementById('open');
    a.textContent = open;
    a.href = 'pulse://birthdays?d=' + encodeURIComponent(payload);
    if (lang === 'fr') bar.querySelector('img').src = '/assets/app-store-badge-fr.svg';
    bar.hidden = false;
  };
  addEventListener('hashchange', show);
  show();
})();
