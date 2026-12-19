# -*- coding: utf-8 -*-
# Accueil : « Cinq autres fonctions » au-dessus de huit téléphones. Titre et sous-titre sans nombre. Se relance sans risque.
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
OT, OS, SP = "Cinq autres fonctions", "Trajet, resto, sondages, priorités, analyses — tout ce dont tu as besoin, sans jongler entre 5 apps.", "qui te font gagner du temps."
NT, NS = "D'autres fonctions", "Tout est dans la même app."
T = {
"en":("More features","It's all in one app."), "de":("Weitere Funktionen,","Alles in einer App."), "es":("Más funciones","Todo en la misma app."),
"ja":("あなたの時間を生み出す、","すべてひとつのアプリに。","そのほかの機能。"), "ko":("시간을 벌어주는","모두 앱 하나에 있어요.","기능이 더 있어요."),
"ar":("ميزات أخرى","كل شيء في تطبيق واحد."), "ru":("Другие функции,","Всё в одном приложении."), "zh-Hans":("更多功能，","全都在同一个 App 里。"),
"it":("Altre funzioni","Tutto nella stessa app."), "pt-BR":("Mais recursos","Tudo no mesmo app."), "pt-PT":("Mais funcionalidades","Tudo na mesma app."),
"tr":("Daha fazla özellik,","Hepsi tek bir uygulamada."), "el":("Κι άλλες λειτουργίες","Όλα στην ίδια εφαρμογή."), "vi":("Nhiều tính năng khác","Tất cả trong một ứng dụng."),
"da":("Flere funktioner,","Det hele i én app."), "nl":("Meer functies","Alles in één app."), "fi":("Lisää ominaisuuksia,","Kaikki samassa sovelluksessa."),
"he":("עוד פיצ'רים","הכול באפליקציה אחת."), "hi":("और भी फ़ीचर","सब कुछ एक ही ऐप में।"), "hu":("További funkciók,","Minden egy appban."),
"id":("Fitur lainnya","Semuanya dalam satu aplikasi."), "ms":("Ciri lain","Semuanya dalam satu app."), "nb":("Flere funksjoner","Alt i én app."),
"pl":("Więcej funkcji,","Wszystko w jednej aplikacji."), "ro":("Alte funcții","Totul în aceeași aplicație."), "sk":("Ďalšie funkcie,","Všetko v jednej appke."),
"sv":("Fler funktioner","Allt i samma app."), "th":("ฟีเจอร์อื่น ๆ","ทุกอย่างอยู่ในแอปเดียว"), "uk":("Інші функції,","Усе в одному застосунку."),
"zh-Hant":("更多功能","全都在同一個 App 裡。"), "ca":("Més funcions","Tot en la mateixa app."), "hr":("Još značajki","Sve u jednoj aplikaciji."),
"cs":("Další funkce,","Všechno v jedné aplikaci."),
}
HU = {"hu": "amikkel időt nyersz."}   # « amivel » accordait avec « öt funkció », au singulier
p = R/"shared/i18n-data.js"; src = p.read_text(encoding="utf-8"); a = src.index("{", src.index("window.PC_I18N")); D, n = json.JSONDecoder().raw_decode(src[a:])
assert set(T) | {"en-US"} == set(D), set(T) ^ set(D)   # en-US ne porte que ses écarts avec l'anglais
for l, d in D.items():
    if l == "en-US": continue
    t = T[l]; d.pop(OT, None); d.pop(OS, None); d[NT], d[NS] = t[0], t[1]
    if len(t) > 2 or l in HU: assert SP in d; d[SP] = t[2] if len(t) > 2 else HU[l]
p.write_text(src[:a] + json.dumps(D, ensure_ascii=False, indent=1) + src[a+n:], encoding="utf-8")
p = R/"index.html"; s = p.read_text(encoding="utf-8")
if OT in s:
    assert s.count(OT) == 1 and s.count(OS) == 1
    p.write_text(s.replace(OT, NT).replace(OS, NS), encoding="utf-8")
print("titre sans nombre", len(T), "langues")
