import re,glob,os
W=os.path.expanduser("~/Developer/PulseCalendar/PulseWidget/"); B=os.path.dirname(os.path.abspath(__file__))+"/src/"
for f in glob.glob(B+"*.swift"): os.remove(f)
SAUF=("Bundle","LiveActivity","Places","VoiceCapture","Talk","NextPrayer","DepartureTrip","LoadWave","FocusActionIntents")
for f in sorted(glob.glob(W+"*.swift")):
    n=os.path.basename(f)
    if any(x in n for x in SAUF): continue
    s=open(f).read()
    s=s.replace("EKEventStore.authorizationStatus(for: .event)","EKAuthorizationStatus.fullAccess")
    s=re.sub(r"(?<![\w.])Date\(\)","bancNow",s)
    s=re.sub(r"private (?!\(set\)|enum|extension)","",s) if n!="WidgetL10n.swift" else s
    s=re.sub(r"\.isDateInToday\(([^()]*)\)",r".isDate(\1, inSameDayAs: bancNow)",s)
    s=s.replace("private extension","extension").replace("private enum","enum")
    s=re.sub(r"@Environment\(\\\.widgetFamily\)\s+(var family)\b",r"@Environment(\\.bancFamily) \1",s)
    s=s.replace("WidgetEvent(id: e.eventIdentifier,","WidgetEvent(id: e.eventIdentifier ?? e.title,")
    if n=="WidgetCalendarFilter.swift":
        a="    func pulseVisibleEvents(from start: Date, to end: Date) -> [EKEvent] {\n"; assert a in s
        s=s.replace(a,a+"        if bancOn { return bancEvents(start, end) }\n")
    if n=="WidgetTheme.swift":
        a="        let parts = WidgetL10n.tr(formatKey).components(separatedBy: \"%@\")\n"; assert a in s
        s=s.replace(a,a+"        if bancOn, parts.count == 2 { return Text(parts[0] + \"\\(Int(date.timeIntervalSince(bancNow) / 60)) min\" + parts[1]) }\n")
    open(B+n,"w").write(s)
