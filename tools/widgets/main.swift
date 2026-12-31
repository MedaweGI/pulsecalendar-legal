import SwiftUI
import WidgetKit
import EventKit
import UIKit

struct BancFamilyKey: EnvironmentKey { static let defaultValue: WidgetFamily = .systemSmall }
extension EnvironmentValues { var bancFamily: WidgetFamily { get { self[BancFamilyKey.self] } set { self[BancFamilyKey.self] = newValue } } }
let bancOn = true
let bancCal: Calendar = { var c = Calendar(identifier: .gregorian); c.timeZone = .current; return c }()
func bancDate(_ d: Int, _ h: Double) -> Date {
    bancCal.date(from: DateComponents(year: 2026, month: 12, day: 1))!.addingTimeInterval(Double(d - 1) * 86400 + h * 3600)
}
let bancNow = bancDate(17, 9.25)
let bancStore = EKEventStore()
func bancColor(_ hex: Int) -> EKCalendar {
    let c = EKCalendar(for: .event, eventStore: bancStore); c.title = "Demo"
    c.cgColor = CGColor(red: Double(hex >> 16 & 255) / 255, green: Double(hex >> 8 & 255) / 255, blue: Double(hex & 255) / 255, alpha: 1); return c
}
let cWork = bancColor(0x3B82F6), cFood = bancColor(0xF59E42), cCar = bancColor(0x8B5CF6), cSport = bancColor(0x22A06B), cFun = bancColor(0xE0527A)
let bancAll: [EKEvent] = {
    var out: [EKEvent] = []
    func add(_ t: String, _ d: Int, _ a: Double, _ b: Double, _ c: EKCalendar) {
        let e = EKEvent(eventStore: bancStore); e.title = t; e.startDate = bancDate(d, a); e.endDate = bancDate(d, b); e.calendar = c; out.append(e)
    }
    add("Team meeting", 17, 10, 11, cWork); add("Lunch with Emma", 17, 12.5, 13.5, cFood); add("Car inspection", 17, 15, 16, cCar)
    add("Yoga", 17, 18, 19, cSport); add("Dinner with friends", 17, 20, 22, cFun)
    // Autres jours : (jour, débuts et fins) ; cinq semaines variées, sans longue barre.
    let plans: [[(Double, Double)]] = [[(9, 11), (11.5, 13), (14, 17)], [(13, 15)], [(12, 13.5)], [], [(9, 11), (11.5, 13), (14, 17)], [(9.5, 10.5), (16, 17)],
        [(10, 12), (15, 16.5)], [(9, 12), (13, 18)], [(12, 13.5)], [(16, 17)], []]
    for i in 0..<34 where i % 11 != 3 { for (k, p) in plans[i % plans.count].enumerated() { add(["Project review", "Call", "Workshop"][k % 3], 18 + i, p.0, p.1, [cWork, cFood, cCar][k % 3]) } }
    return out
}()
func bancEvents(_ a: Date, _ b: Date) -> [EKEvent] { bancAll.filter { $0.startDate < b && $0.endDate > a } }

@MainActor func rendre(_ nom: String, _ w: CGFloat, _ h: CGFloat, marge: CGFloat, famille: WidgetFamily, sombre: Bool, verrou: Bool = false, dossier: String, _ v: some View) {
    let vue = v.padding(marge).frame(width: w, height: h)
        .background { if !verrou { WidgetThemeBackground(colorThemeRaw: "auto", appearanceModeRaw: "auto") } }
        .environment(\.bancFamily, famille)
        .environment(\.widgetRenderingMode, verrou ? .vibrant : .fullColor)
        .environment(\.colorScheme, sombre || verrou ? .dark : .light)
        .environment(\.locale, WidgetL10n.deviceLocale)
        .foregroundStyle(sombre || verrou ? Color.white : Color.black)
    let r = ImageRenderer(content: vue); r.scale = 3; r.isOpaque = !verrou
    UITraitCollection(userInterfaceStyle: sombre || verrou ? .dark : .light).performAsCurrent {
        guard let d = r.uiImage?.pngData() else { print("RATÉ", nom); return }
        try! d.write(to: URL(fileURLWithPath: dossier + "/" + nom + ".png")); print("ok", nom)
    }
}

@MainActor func tout(_ dossier: String, _ theme: String, sombre: Bool) async {
    let s = UserDefaults(suiteName: "group.Medawe.PulseCalendar")!
    s.set(theme, forKey: "pulse_widget_current_theme_id"); s.set(false, forKey: "pulse_24h"); s.set(sombre, forKey: "pulse_widget_theme_isDark")
    s.set(true, forKey: "pulse_is_premium_v1"); s.set(false, forKey: "pulse_widget_show_school_holidays")
    try? FileManager.default.createDirectory(atPath: dossier, withIntermediateDirectories: true)
    let L: CGFloat = 382, M: CGFloat = 364, S: CGFloat = 170
    func r(_ n: String, _ w: CGFloat, _ h: CGFloat, _ f: WidgetFamily, _ m: CGFloat = 16, _ v: some View) { rendre(n, w, h, marge: m, famille: f, sombre: sombre, dossier: dossier, v) }
    func l(_ n: String, _ v: some View) { rendre(n, 172, 76, marge: 0, famille: .accessoryRectangular, sombre: sombre, verrou: true, dossier: dossier, v) }
    r("dayagenda", M, L, .systemLarge, 16, PulseDayAgendaWidgetView(entry: PulseDayAgendaProvider().buildEntry(family: .systemLarge, now: bancNow)))
    let c = PulseAvailabilityConfigIntent()
    r("avail", M, L, .systemLarge, 16, AvailabilityFrame(entry: PulseAvailabilityProvider(weeks: false).entry(c, at: bancNow)) { [e = PulseAvailabilityProvider(weeks: false).entry(c, at: bancNow)] in AvailabilityWeekView(entry: e, ink: $0) })
    let dens = PulseAvailabilityProvider(weeks: true).entry(c, at: bancNow)
    r("density", M, L, .systemLarge, 16, AvailabilityFrame(entry: dens) { AvailabilityDensityView(entry: dens, ink: $0) })
    r("agenda", M, S, .systemMedium, 16, AgendaMediumView(entry: AgendaProvider().makeEntry(at: bancNow, reminders: [])))
    func b(_ n: String, _ d: Int) -> WidgetBirthdays.Item { .init(name: n, date: bancDate(d, 0), daysUntil: d - 17) }
    r("birthdays", M, S, .systemMedium, 16, PulseBirthdayWidgetView(entry: PulseBirthdayEntry(date: bancNow, items: [b("Emma Carter", 18), b("Liam Brooks", 22), b("Olivia Reed", 29)], needsCalendarAccess: false)))
    r("icon", S, S, .systemSmall, 0, PulseIconWidgetView(entry: PulseIconEntry(date: bancNow)))
    let up = UpcomingSmallProvider(); r("upcoming", S, S, .systemSmall, 16, UpcomingSmallView(entry: up.entry(at: bancNow, events: up.fetch(from: bancNow), reminders: [])))
    let pr = PulseProvider(includeReminders: false); let e = pr.makeEntry(for: bancNow, events: pr.fetchEvents(at: bancNow, store: bancStore), store: bancStore)
    var mois = e; mois.showWeekNumbers = false; mois.colorThemeRaw = "auto"
    r("month", S, S, .systemSmall, 0, SmallMonthView(entry: mois))
    r("seasons", S, S, .systemSmall, 16, SeasonsWidgetView(entry: SeasonsEntry(date: bancNow, content: .ready(month: bancDate(1, 0), fruits: ["Clementine", "chestnut"], vegetables: ["Pumpkin", "leek"], flowers: ["Hellebore"], moon: "moonphase.first.quarter", southern: false))))
    l("lock-next", AccessoryRectangularView(entry: e)); l("lock-upcoming", AccessoryRectangularUpcomingView(entry: e))
    l("lock-weeks", ThreeWeeksLockView(entry: ThreeWeeksEntry(date: bancNow, loads: ThreeWeeksLoad.sample(from: bancNow, calendar: .current))))
    l("lock-battery", DayBatteryRectangularView(entry: PulseDayBatteryEntry(date: bancNow, score: 78, hasFreshScore: true, isPremiumLocked: false)))
}
let out = CommandLine.arguments[1]
Task { @MainActor in
    await tout(out + "/clair/en", "noirEtBlanc", sombre: false)
    await tout(out + "/sombre/en", "noirAbsoluRouge", sombre: true)
    exit(0)
}
RunLoop.main.run()
