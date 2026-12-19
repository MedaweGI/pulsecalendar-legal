# -*- coding: utf-8 -*-
"""Tableau comparatif, relevé du 19/12/2026 (preuves : ~/.pulse-signing/comparatif_20261219). Lancé par sortie.sh, avant prochaine.py.
Une lettre par app, dans l'ordre Apple, Google, Fantastical, Readdle, Structured, TimeTree, Cozi : o oui, p en partie, n non trouvé, g gratuite.
Dans le doute, « en partie » profite au concurrent."""
import json, re, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
A, B, C, L, W = "Assistant qui montre son plan avant d'agir", "Alerte si le trajet ne tient pas entre deux rendez-vous", "Carte de tes rendez-vous passés", "Lieux à voir, reliés à l'agenda", "Android, Windows ou web"
N = "L'assistant de Pulse demande un appareil et une langue compatibles avec Apple Intelligence."
ROWS = [("App Mac","onooonn"),("Apple Watch","oooooon"),("Widgets et Activités en direct","ppopopp"),("Saisie en langage naturel","opooopo"),(A,"ppppopn"),
 ("Météo dans l'agenda","nnoonnn"),("Heure de départ selon le trafic","oponnnn"),(B,"pnpnnnn"),(C,"nnnnnnn"),(L,"nnnnnpn"),("Notes et journal","ppppppp"),
 ("Minuteur de concentration","nnnnonn"),("Suivi des habitudes","nnnopnp"),("Jours fériés intégrés","oooonon"),("Vacances scolaires intégrées","nnppnnp"),
 ("Horaires décalés (3x8, cycles)","nnpnnpn"),("Garde alternée","nnnnnnn"),("Page de réservation","noonnnn"),("Sondage pour trouver une date","nnonnnn"),
 ("Calendriers partagés","oopppoo"),("Achat à vie possible","ggnponn"),("Partage familial d'Apple","ggpoonp"),("Aucun pistage publicitaire","ooononn"),(W,"popnooo")]
OUT = ["iPhone et iPad", "Rappels et tâches", "Plus de 50 thèmes", "Assistant IA dans l'app", "Android et web"]
T = {
"en":["Assistant that shows its plan before acting","Alert when travel won't fit between two events","Map of your past events","Places to visit, linked to your calendar","Android, Windows or web","Pulse's assistant needs a device and a language that support Apple Intelligence."],
"de":["Assistent, der seinen Plan zeigt, bevor er handelt","Warnung, wenn der Weg nicht zwischen zwei Termine passt","Karte deiner vergangenen Termine","Orte auf deiner Merkliste, mit dem Kalender verknüpft","Android, Windows oder Web","Der Assistent von Pulse braucht ein Gerät und eine Sprache, die Apple Intelligence unterstützen."],
"es":["Asistente que muestra su plan antes de actuar","Aviso si el trayecto no cabe entre dos citas","Mapa de tus citas pasadas","Lugares por visitar, vinculados al calendario","Android, Windows o web","El asistente de Pulse necesita un dispositivo y un idioma compatibles con Apple Intelligence."],
"it":["Assistente che mostra il suo piano prima di agire","Avviso se lo spostamento non ci sta tra due appuntamenti","Mappa dei tuoi appuntamenti passati","Luoghi da vedere, collegati al calendario","Android, Windows o web","L'assistente di Pulse richiede un dispositivo e una lingua compatibili con Apple Intelligence."],
"pt-BR":["Assistente que mostra o plano antes de agir","Alerta quando o trajeto não cabe entre dois compromissos","Mapa dos seus compromissos passados","Lugares para conhecer, ligados à agenda","Android, Windows ou web","O assistente do Pulse precisa de um aparelho e de um idioma compatíveis com a Apple Intelligence."],
"pt-PT":["Assistente que mostra o plano antes de agir","Alerta quando o trajeto não cabe entre dois compromissos","Mapa dos teus compromissos passados","Locais a visitar, ligados ao calendário","Android, Windows ou web","O assistente do Pulse precisa de um dispositivo e de um idioma compatíveis com a Apple Intelligence."],
"nl":["Assistent die eerst zijn plan laat zien","Waarschuwing als de reis niet tussen twee afspraken past","Kaart van je afgelopen afspraken","Te bezoeken plekken, gekoppeld aan je agenda","Android, Windows of web","De assistent van Pulse vraagt om een apparaat en een taal die Apple Intelligence ondersteunen."],
"da":["Assistent, der viser sin plan, før den handler","Advarsel, når turen ikke kan nås mellem to aftaler","Kort over dine tidligere aftaler","Steder, du vil besøge, koblet til kalenderen","Android, Windows eller web","Assistenten i Pulse kræver en enhed og et sprog, der understøtter Apple Intelligence."],
"nb":["Assistent som viser planen sin før den handler","Varsel når du ikke rekker turen mellom to avtaler","Kart over tidligere avtaler","Steder du vil besøke, koblet til kalenderen","Android, Windows eller nett","Assistenten i Pulse krever en enhet og et språk som støtter Apple Intelligence."],
"sv":["Assistent som visar sin plan innan den agerar","Varning när resan inte hinns med mellan två bokningar","Karta över dina tidigare bokningar","Platser att besöka, kopplade till kalendern","Android, Windows eller webb","Assistenten i Pulse kräver en enhet och ett språk som stöder Apple Intelligence."],
"fi":["Avustaja, joka näyttää suunnitelmansa ennen kuin toimii","Varoitus, kun matka ei mahdu kahden tapaamisen väliin","Kartta menneistä tapaamisistasi","Käymättä olevat paikat, yhdistettynä kalenteriin","Android, Windows tai verkko","Pulsen avustaja vaatii laitteen ja kielen, jotka tukevat Apple Intelligencea."],
"pl":["Asystent, który pokazuje plan, zanim coś zrobi","Ostrzeżenie, gdy nie zdążysz dojechać między dwoma spotkaniami","Mapa twoich minionych spotkań","Miejsca do odwiedzenia, połączone z kalendarzem","Android, Windows lub przeglądarka","Asystent Pulse wymaga urządzenia i języka obsługujących Apple Intelligence."],
"cs":["Asistent, který ukáže plán, než něco udělá","Upozornění, když se cesta mezi dvě schůzky nevejde","Mapa tvých minulých schůzek","Místa k návštěvě, propojená s kalendářem","Android, Windows nebo web","Asistent v Pulse vyžaduje zařízení a jazyk, které podporují Apple Intelligence."],
"sk":["Asistent, ktorý ukáže plán, skôr než niečo urobí","Upozornenie, keď sa cesta medzi dve stretnutia nezmestí","Mapa tvojich minulých stretnutí","Miesta na návštevu, prepojené s kalendárom","Android, Windows alebo web","Asistent v Pulse vyžaduje zariadenie a jazyk, ktoré podporujú Apple Intelligence."],
"hr":["Asistent koji pokaže plan prije nego što nešto učini","Upozorenje kad put ne stane između dva termina","Karta tvojih prošlih termina","Mjesta za posjetiti, povezana s kalendarom","Android, Windows ili web","Asistent u Pulseu traži uređaj i jezik koji podržavaju Apple Intelligence."],
"hu":["Asszisztens, amely előbb megmutatja a tervét","Figyelmeztetés, ha az út nem fér bele két időpont közé","Térkép a korábbi időpontjaidról","Megnéznivaló helyek, a naptárhoz kapcsolva","Android, Windows vagy web","A Pulse asszisztenséhez olyan eszköz és nyelv kell, amelyet az Apple Intelligence támogat."],
"ro":["Asistent care îți arată planul înainte să acționeze","Alertă când drumul nu încape între două programări","Harta programărilor tale trecute","Locuri de vizitat, legate de calendar","Android, Windows sau web","Asistentul Pulse are nevoie de un dispozitiv și de o limbă compatibile cu Apple Intelligence."],
"ca":["Assistent que ensenya el pla abans d'actuar","Avís si el trajecte no hi cap entre dues cites","Mapa de les teves cites passades","Llocs per visitar, vinculats al calendari","Android, Windows o web","L'assistent de Pulse necessita un dispositiu i un idioma compatibles amb Apple Intelligence."],
"el":["Βοηθός που δείχνει το σχέδιό του πριν κάνει κάτι","Ειδοποίηση όταν η διαδρομή δεν χωράει ανάμεσα σε δύο ραντεβού","Χάρτης με τα περασμένα ραντεβού σου","Μέρη για επίσκεψη, συνδεδεμένα με το ημερολόγιο","Android, Windows ή web","Ο βοηθός του Pulse χρειάζεται συσκευή και γλώσσα που υποστηρίζουν το Apple Intelligence."],
"ru":["Помощник, который сначала показывает план","Предупреждение, если не успеть доехать между двумя встречами","Карта твоих прошедших встреч","Места, которые хочется посетить, в связке с календарём","Android, Windows или веб","Помощнику Pulse нужны устройство и язык с поддержкой Apple Intelligence."],
"uk":["Помічник, який спершу показує план","Попередження, якщо не встигнути доїхати між двома зустрічами","Карта твоїх минулих зустрічей","Місця, які хочеться відвідати, у зв'язці з календарем","Android, Windows або веб","Помічнику Pulse потрібні пристрій і мова з підтримкою Apple Intelligence."],
"tr":["Harekete geçmeden önce planını gösteren asistan","Yol iki randevu arasına sığmadığında uyarı","Geçmiş randevularının haritası","Takvime bağlı gidilecek yerler","Android, Windows veya web","Pulse asistanı için Apple Intelligence'ı destekleyen bir cihaz ve dil gerekir."],
"ar":["مساعد يعرض خطته قبل التنفيذ","تنبيه عندما لا يكفي الوقت للطريق بين موعدين","خريطة مواعيدك السابقة","أماكن للزيارة، مرتبطة بالتقويم","Android أو Windows أو الويب","يحتاج مساعد Pulse إلى جهاز ولغة يدعمان Apple Intelligence."],
"he":["עוזר שמציג את התוכנית שלו לפני שהוא פועל","התראה כשהדרך לא נכנסת בין שתי פגישות","מפה של הפגישות הקודמות שלך","מקומות לבקר בהם, מקושרים ליומן","Android, Windows או Web","העוזר של Pulse דורש מכשיר ושפה שתומכים ב-Apple Intelligence."],
"hi":["सहायक जो कुछ करने से पहले अपनी योजना दिखाता है","दो अपॉइंटमेंट के बीच पहुँचने का समय न हो तो चेतावनी","आपके पिछले अपॉइंटमेंट का नक्शा","जहाँ जाना है वे जगहें, कैलेंडर से जुड़ी हुई","Android, Windows या वेब","Pulse के सहायक के लिए ऐसा डिवाइस और ऐसी भाषा चाहिए जिन पर Apple Intelligence चलता हो।"],
"th":["ผู้ช่วยที่แสดงแผนให้ดูก่อนลงมือทำ","แจ้งเตือนเมื่อเดินทางไม่ทันระหว่างสองนัด","แผนที่นัดหมายที่ผ่านมาของคุณ","สถานที่ที่อยากไป เชื่อมกับปฏิทิน","Android, Windows หรือเว็บ","ผู้ช่วยของ Pulse ต้องใช้อุปกรณ์และภาษาที่รองรับ Apple Intelligence"],
"vi":["Trợ lý cho xem kế hoạch trước khi làm","Cảnh báo khi không kịp di chuyển giữa hai cuộc hẹn","Bản đồ các cuộc hẹn đã qua của bạn","Những nơi muốn đến, gắn với lịch","Android, Windows hoặc web","Trợ lý của Pulse cần thiết bị và ngôn ngữ hỗ trợ Apple Intelligence."],
"id":["Asisten yang menunjukkan rencananya sebelum bertindak","Peringatan jika perjalanan tidak cukup di antara dua janji","Peta janji temumu yang sudah lewat","Tempat yang ingin dikunjungi, terhubung ke kalender","Android, Windows, atau web","Asisten Pulse memerlukan perangkat dan bahasa yang mendukung Apple Intelligence."],
"ms":["Pembantu yang menunjukkan pelannya sebelum bertindak","Amaran apabila masa perjalanan tidak cukup antara dua janji temu","Peta janji temu anda yang lalu","Tempat untuk dilawati, dikaitkan dengan kalendar","Android, Windows atau web","Pembantu Pulse memerlukan peranti dan bahasa yang menyokong Apple Intelligence."],
"ja":["実行前にプランを見せるアシスタント","2つの予定の間で移動が間に合わないときの通知","過去の予定の地図","行きたい場所をカレンダーと連携","Android、Windows、ウェブ","Pulseのアシスタントを使うには、Apple Intelligenceに対応したデバイスと言語が必要です。"],
"ko":["실행 전에 계획을 보여 주는 어시스턴트","두 일정 사이에 이동할 시간이 부족하면 알림","지난 일정의 지도","캘린더와 연결된 가고 싶은 곳","Android, Windows 또는 웹","Pulse 어시스턴트를 쓰려면 Apple Intelligence를 지원하는 기기와 언어가 필요합니다."],
"zh-Hans":["先展示计划再执行的助理","两个日程之间来不及赶路时提醒","过往日程地图","想去的地方，与日历相连","Android、Windows 或网页版","Pulse 的助理需要支持 Apple 智能的设备和语言。"],
"zh-Hant":["先顯示計畫再執行的助理","兩個行程之間來不及趕路時提醒","過往行程地圖","想去的地方，與行事曆相連","Android、Windows 或網頁版","Pulse 的助理需要支援 Apple Intelligence 的裝置和語言。"],
}
KEYS = [A, B, C, L, W, N]; assert all(len(v) == 6 for v in T.values()) and all(len(c) == 7 for _, c in ROWS) and len(ROWS) == 24
mark = lambda c, t: f'<span class="cmpt-mark cmpt-{c}" aria-hidden="true"></span><span class="cmpt-sr">{t}</span>'
CELL = {"o": mark("y","Oui"), "p": mark("p","En partie"), "n": mark("n","Non trouvé"), "g": '<span class="cmpt-free">Gratuite</span>'}
body = "\n".join(f'        <tr><th scope="row">{html.escape(t, quote=False)}</th><td class="cmpt-pulse">{CELL["n" if t == W else "o"]}</td>' + "".join(f"<td>{CELL[c]}</td>" for c in cs) + "</tr>" for t, cs in ROWS)
OLDN, NEWN = "Relevé du 4 décembre 2026", "Relevé du 19 décembre 2026"

# ---- les deux pages
for f in ("index.html", "compare/index.html"):
    p = R/f; s = p.read_text(encoding="utf-8"); i = s.index('<table class="cmpt">'); j = s.index("</table>", i)
    assert CELL["g"] in s[i:j] and CELL["o"] in s[i:j], "présentation des cases changée"
    t, n = re.subn(r"<tbody>.*?</tbody>", lambda m: f"<tbody>\n{body}\n      </tbody>", s[i:j], flags=re.S); assert n == 1
    s = s[:i] + t + s[j:]
    if OLDN in s: s = s.replace(OLDN, NEWN)
    k = s.index("</p>", s.index(NEWN)) + 4
    if N not in s: s = s[:k] + f'\n  <p class="cmpt-note">{N}</p>' + s[k:]
    s = s.replace("Une seule app au lieu de cinq.", "Une seule app au lieu de dix.")
    assert s.count(NEWN) == s.count(N) == 1; p.write_text(s, encoding="utf-8")
# ---- Pulse face à Fantastical : mêmes réponses que le tableau
p = R/"compare/fantastical.html"; s = p.read_text(encoding="utf-8")
s, n = re.subn(r'(<td>Vacances scolaires et ponts</td>\s*<td[^>]*>[^<]*</td>\s*)<td[^>]*>[^<]*</td>', r'\1<td>En partie : calendriers à ajouter depuis son catalogue (Premium)</td>', s, flags=re.S); assert n == 1, n
p.write_text(s, encoding="utf-8")

# ---- première colonne un peu plus large sur ordinateur : « rendez-vous » ne se coupe plus
p = R/"shared/home.css"; s = p.read_text(encoding="utf-8"); w = ".cmpt thead th:first-child { width: %dpx; }"
if w % 264 not in s: assert s.count(w % 220) == 1; p.write_text(s.replace(w % 220, w % 264), encoding="utf-8")

V = r"shared/home\.css\?v=apple(\d+)"; v = int(re.search(V, (R/"index.html").read_text(encoding="utf-8"))[1]) + 1   # prochaine.py monte l'accueil d'un cran
p = R/"compare/index.html"; s, n = re.subn(V, f"shared/home.css?v=apple{v}", p.read_text(encoding="utf-8")); assert n == 1; p.write_text(s, encoding="utf-8")

# ---- dictionnaire
p = R/"shared/i18n-data.js"; src = p.read_text(encoding="utf-8"); a = src.index("{", src.index("window.PC_I18N")); D, n = json.JSONDecoder().raw_decode(src[a:])
assert set(T) | {"en-US"} == set(D), set(T) ^ set(D)
pages = "".join(x.read_text(encoding="utf-8") for g in ("*.html", "*/*.html", "src/*.js") for x in R.glob(g))
for l, d in D.items():
    if l == "en-US": continue
    d.update(zip(KEYS, T[l]))
    for k in [k for k in d if k.startswith(OLDN)]:
        v = d.pop(k); assert v.count("4") == 1, (l, v); d[k.replace(OLDN, NEWN)] = v.replace("4", "19")
    for k in OUT:
        if f">{k}<" not in pages and f'"{k}"' not in pages: d.pop(k, None)
    for t, _ in ROWS: assert t in d, (l, t)
p.write_text(src[:a] + json.dumps(D, ensure_ascii=False, indent=1) + src[a+n:], encoding="utf-8")
print("tableau :", len(ROWS), "lignes,", len(T), "langues")
