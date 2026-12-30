from login_guard import read_logs, check_login

logs = read_logs()

if logs is None:
    exit()

alert_count = 0
invalid_count = 0

for log in logs:
    alerts = check_login(log)

    if "OGILTIG LOGGRAD" in alerts:
        invalid_count += 1

    for alert in alerts:
        alert_count += 1
        print("VARNING!", alert, log["username"], log["ip"], log["time"])

print("\n========== SECURITY REPORT ==========")
print(f"Totala loggrader: {len(logs)}")
print(f"Totala varningar: {alert_count}")
print(f"Ogiltiga loggrader: {invalid_count}")
print("=====================================")