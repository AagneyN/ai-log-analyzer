def parse_logs(log_file):
    logs=[]

    for line in log_file:
        line = line.decode("utf-8").strip()

        if line:
            logs.append(line)

    return logs
