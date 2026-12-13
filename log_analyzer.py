
def analyze_logs(file_path):
    counts = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "CRITICAL": 0
    }

    critical_logs = []

    with open(file_path, "r") as file:
        for line in file:
            for level in counts:
                if f" {level} " in line:
                    counts[level] += 1

                    if level == "CRITICAL":
                        critical_logs.append(line.strip())

                    break

    return counts, critical_logs
