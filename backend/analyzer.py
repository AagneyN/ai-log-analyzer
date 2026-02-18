def analyze_logs(logs):
    summary={
        "INFO": [],
        "WARNING": [],
        "ERROR": [],
        "CRITICAL": []
    }

    for log in logs:
        if log.startswith("INFO"):
            summary["INFO"].append(log)
        elif log.startswith("WARNING"):
            summary["WARNING"].append(log)
        elif log.startswith("ERROR"):
            summary["ERROR"].append(log)
        elif log.startswith("CRITICAL"):
            summary["CRITICAL"].append(log)

    return summary