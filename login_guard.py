import csv

APPROVED_IPS = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30"
]


def read_logs():
    try:
        with open("logs.csv", "r") as file:
            reader = csv.DictReader(file, delimiter=",")
            logs = list(reader)

        return logs

    except FileNotFoundError:
        print("FEL: logs.csv saknas. Inloggningarna kunde inte kontrolleras.")
        return None


def is_night(time):
    start = "00:00"
    end = "05:00"

    return start <= time < end


def check_login(log):
    if not log.get("time") or not log.get("ip") or not log.get("username"):
        return ["OGILTIG LOGGRAD"]

    alerts = []

    if is_night(log["time"]):
        alerts.append("NATTINLOGGNING")

    if log["ip"] not in APPROVED_IPS:
        alerts.append("OKÄND IP-ADRESS")

    return alerts