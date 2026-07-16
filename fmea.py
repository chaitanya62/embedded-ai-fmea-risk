# FMEA Risk Prioritization — Embedded AI Project
# RPN = Severity × Occurrence × Detection

risk_events = [
    ("Rain slice performance shortfall",   7, 6, 6),
    ("Night slice retraining loop",        8, 6, 5),
    ("Drift monitoring gap",               8, 4, 7),
    ("Integration interface mismatch",     9, 4, 5),
    ("Latency budget exceedance",          8, 5, 4),
    ("V&V scenario coverage gap",          7, 4, 5),
]

for risk, S, O, D in risk_events:
    RPN = S * O * D
    priority = "HIGH" if RPN > 200 else "MEDIUM" if RPN >= 100 else "LOW"
    print(f"{RPN:>4} [{priority:<6}]  {risk}")
