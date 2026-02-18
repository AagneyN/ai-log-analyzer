def generate_summary(log_summary):
    report = []

    if log_summary["CRITICAL"]:
        report.append("🚨 Critical issues detected. Immediate action required.")

    if log_summary["ERROR"]:
        report.append(f"❌ {len(log_summary['ERROR'])} errors found related to system/database failures.")

    if log_summary["WARNING"]:
        report.append(f"⚠️ {len(log_summary['WARNING'])} warnings detected (performance issues).")

    if not report:
        report.append("✅ System logs look healthy. No major issues found.")

    return "\n".join(report)
