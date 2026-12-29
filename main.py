from login_guard import read_logs, check_login

logs = read_logs()

alert_count = 0

for log in logs:
    alert = check_login(log)

    if alert:
        alert_count += 1
        print("VARNING!", alert, log["username"], log["ip"], log["time"])

print(f"Total alerts: {alert_count}")