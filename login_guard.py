import csv

APPROVED_IPS = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30"
]

def read_logs():
    with open("logs.csv", "r") as file:
        reader = csv.DictReader(file, delimiter=",")
        logs = list(reader)

    return logs

def is_night(time):
    return "00:00" <= time < "05:00"

def check_login(log):
    if is_night(log["time"]):
        return "NATTINLOGGNING"

    if log["ip"] not in APPROVED_IPS:
        return "OKÄND IP-ADRESS"

    return None