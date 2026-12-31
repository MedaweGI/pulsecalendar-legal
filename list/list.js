// Liste de rappels envoyée depuis Pulse. Elle est écrite dans l'adresse après le « # » :
// cette partie n'est jamais envoyée au serveur, tout se lit ici, dans le navigateur.
// Même format que ReminderListPack.swift.
(() => {
  'use strict';
  // [envoyé par, lien incomplet, bouton]
  const TEXTS = {
 "ar": ["من %@", "هذا الرابط غير مكتمل. اطلب إرساله مرة أخرى.", "فتح في Pulse"],
 "ca": ["Enviat per %@", "Aquest enllaç està incomplet. Demana que te'l tornin a enviar.", "Obre a Pulse"],
 "cs": ["Posílá %@", "Odkaz není úplný. Požádej o nové odeslání.", "Otevřít v Pulse"],
 "da": ["Sendt af %@", "Linket er ikke komplet. Bed om at få det sendt igen.", "Åbn i Pulse"],
 "de": ["Gesendet von %@", "Der Link ist unvollständig. Bitte um erneutes Senden.", "In Pulse öffnen"],
 "el": ["Από %@", "Ο σύνδεσμος δεν είναι πλήρης. Ζήτησε να σου τον ξαναστείλουν.", "Άνοιγμα στο Pulse"],
 "en": ["Sent by %@", "This link is incomplete. Ask for it to be sent again.", "Open in Pulse"],
 "es": ["Enviado por %@", "Este enlace está incompleto. Pide que te lo envíen de nuevo.", "Abrir en Pulse"],
 "fi": ["Lähettäjä: %@", "Linkki on vajaa. Pyydä lähettämään se uudelleen.", "Avaa Pulsessa"],
 "fr": ["Envoyé par %@", "Ce lien est incomplet. Demande qu'on te le renvoie.", "Ouvrir dans Pulse"],
 "he": ["נשלח מאת %@", "הקישור לא שלם. כדאי לבקש שישלחו אותו שוב.", "פתיחה ב-Pulse"],
 "hi": ["%@ ने भेजा", "यह लिंक अधूरा है। इसे दोबारा भेजने को कहें।", "Pulse में खोलें"],
 "hr": ["Šalje %@", "Poveznica nije potpuna. Zatraži da ti se ponovno pošalje.", "Otvori u Pulseu"],
 "hu": ["Küldte: %@", "A hivatkozás hiányos. Kérd, hogy küldjék el újra.", "Megnyitás a Pulse-ban"],
 "id": ["Dikirim oleh %@", "Tautan ini tidak lengkap. Minta dikirim ulang.", "Buka di Pulse"],
 "it": ["Inviato da %@", "Questo link è incompleto. Chiedi che te lo rimandino.", "Apri in Pulse"],
 "ja": ["%@さんから", "リンクが途中で切れています。もう一度送ってもらってください。", "Pulseで開く"],
 "ko": ["%@ 님이 보냄", "링크가 완전하지 않습니다. 다시 보내 달라고 요청하세요.", "Pulse에서 열기"],
 "ms": ["Dihantar oleh %@", "Pautan ini tidak lengkap. Minta ia dihantar semula.", "Buka dalam Pulse"],
 "nb": ["Sendt av %@", "Lenken er ufullstendig. Be om å få den sendt på nytt.", "Åpne i Pulse"],
 "nl": ["Verstuurd door %@", "Deze link is onvolledig. Vraag of die opnieuw wordt verstuurd.", "Open in Pulse"],
 "pl": ["Wysyła %@", "Link jest niepełny. Poproś o ponowne wysłanie.", "Otwórz w Pulse"],
 "pt-BR": ["Enviado por %@", "Este link está incompleto. Peça para enviarem de novo.", "Abrir no Pulse"],
 "pt-PT": ["Enviado por %@", "Esta ligação está incompleta. Pede que ta enviem de novo.", "Abrir no Pulse"],
 "ro": ["Trimis de %@", "Linkul este incomplet. Cere să ți se trimită din nou.", "Deschide în Pulse"],
 "ru": ["Отправитель: %@", "Ссылка неполная. Попроси отправить её ещё раз.", "Открыть в Pulse"],
 "sk": ["Posiela %@", "Odkaz nie je úplný. Požiadaj o nové odoslanie.", "Otvoriť v Pulse"],
 "sv": ["Skickat av %@", "Länken är ofullständig. Be om att få den skickad igen.", "Öppna i Pulse"],
 "th": ["ส่งโดย %@", "ลิงก์นี้ไม่สมบูรณ์ ขอให้ส่งมาอีกครั้ง", "เปิดใน Pulse"],
 "tr": ["Gönderen: %@", "Bu bağlantı eksik. Yeniden gönderilmesini iste.", "Pulse'ta aç"],
 "uk": ["Надсилає %@", "Посилання неповне. Попроси надіслати його ще раз.", "Відкрити в Pulse"],
 "vi": ["%@ đã gửi", "Liên kết này không đầy đủ. Hãy nhờ gửi lại.", "Mở trong Pulse"],
 "zh-Hans": ["来自 %@", "链接不完整，请让对方重新发送。", "在 Pulse 中打开"],
 "zh-Hant": ["來自 %@", "連結不完整，請對方重新傳送。", "在 Pulse 中打開"]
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
  const lang = pick(), [from, broken, open] = TEXTS[lang];
  // À retirer quand la version de Pulse qui reçoit les listes est sortie.
  const SOON = {"fr":"Bientôt en 2.5.1","ar":"قريبًا في 2.5.1","ca":"Aviat a la 2.5.1","cs":"Brzy ve verzi 2.5.1","da":"På vej i 2.5.1","de":"Bald in 2.5.1","el":"Σύντομα στην 2.5.1","en":"Coming in 2.5.1","es":"Pronto en la 2.5.1","fi":"Tulossa versiossa 2.5.1","he":"בקרוב בגרסה 2.5.1","hi":"2.5.1 में आ रहा है","hr":"Uskoro u 2.5.1","hu":"Hamarosan a 2.5.1 verzióban","id":"Segera di 2.5.1","it":"In arrivo con la 2.5.1","ja":"2.5.1で登場","ko":"2.5.1에서 출시 예정","ms":"Akan datang dalam 2.5.1","nb":"Kommer i 2.5.1","nl":"Binnenkort in 2.5.1","pl":"Wkrótce w 2.5.1","pt-BR":"Em breve na 2.5.1","pt-PT":"Em breve na 2.5.1","ro":"În curând în 2.5.1","ru":"Скоро в 2.5.1","sk":"Čoskoro vo verzii 2.5.1","sv":"Kommer i 2.5.1","th":"เร็วๆ นี้ใน 2.5.1","tr":"Yakında 2.5.1 ile","uk":"Незабаром у 2.5.1","vi":"Sắp có trong 2.5.1","zh-Hans":"即将随 2.5.1 推出","zh-Hant":"即將隨 2.5.1 推出"};
  const el = (tag, text, cls) => {
    const n = document.createElement(tag);
    if (text !== undefined) n.textContent = text;
    if (cls) n.className = cls;
    return n;
  };

  // « 20270105 » ou « 202701051030 », à l'heure de la montre.
  const when = s => {
    const n = [s.slice(0, 4), s.slice(4, 6), s.slice(6, 8), s.slice(8, 10) || 0, s.slice(10, 12) || 0].map(Number);
    const d = new Date(Date.UTC(n[0], n[1] - 1, n[2], n[3], n[4]));
    const opts = { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' };
    if (n[0] !== new Date().getFullYear()) opts.year = 'numeric';
    if (s.length === 12) Object.assign(opts, { hour: 'numeric', minute: '2-digit' });
    return new Intl.DateTimeFormat(lang, opts).format(d);
  };
  // « Tomates (1,2 kg) » : la quantité passe à droite.
  const parts = title => {
    const m = /^(.*\S)\s*\((\p{Nd}[^()]{0,13})\)$/u.exec(title);
    return m ? [m[1], m[2]] : [title, ''];
  };

  const read = async payload => {
    if (!payload || payload.length > 60000 || !/^[\w-]+$/.test(payload)) return null;
    const bytes = Uint8Array.from(atob(payload.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
    const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
    const lines = (await new Response(stream).text()).split('\n'), head = lines[0].split('\t');
    if (head.length !== 6 || head[0] !== '1' || !head[3]) return null;
    const groups = [];
    let count = 0;
    for (const l of lines.slice(1)) {
      const f = l.split('\t');
      if (f.length !== 2) return null;
      if (f[0] === '#') { groups.push({ title: f[1], items: [] }); continue; }
      if (!groups.length || !f[1] || !/^(\d{8}|\d{12})?$/.test(f[0])) return null;
      groups[groups.length - 1].items.push({ due: f[0], title: f[1] });
      count++;
    }
    return count > 0 && count <= 500 && count === Number(head[1]) ? { from: head[2], name: head[3], groups } : null;
  };

  const show = async () => {
    const payload = location.hash.slice(1), main = document.getElementById('main'), bar = document.getElementById('bar');
    const canRead = 'DecompressionStream' in window;
    let list = null;
    try { list = canRead ? await read(payload) : null; } catch (e) { /* lien abîmé */ }
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'ar' || lang === 'he' ? 'rtl' : 'ltr';
    document.title = (list ? list.name + ' · ' : '') + 'Pulse Calendar';
    main.replaceChildren();
    // Vieux navigateur : on ne peut pas lire la liste ici, Pulse le peut.
    if (!list && (canRead || !payload)) {
      main.append(el('p', broken, 'alert'));
      bar.hidden = true;
      return;
    }
    if (list) {
      main.append(el('h1', list.name));
      if (list.from) main.append(el('p', from.replace('%@', list.from), 'from'));
      for (const g of list.groups) {
        const ul = el('ul');
        if (g.title) main.append(el('h2', g.title));
        main.append(ul);
        for (const i of g.items) {
          const li = el('li'), [name, quantity] = parts(i.title), side = quantity || (i.due && when(i.due));
          li.append(el('span', name));
          if (side) li.append(el('small', side));
          ul.append(li);
        }
      }
    }
    const a = document.getElementById('open');
    a.textContent = open + (SOON ? ' · ' + SOON[lang] : '');
    a.href = 'pulse://list?d=' + encodeURIComponent(payload);
    if (lang === 'fr') bar.querySelector('img').src = '/assets/app-store-badge-fr.svg';
    bar.hidden = false;
  };
  addEventListener('hashchange', show);
  show();
})();
