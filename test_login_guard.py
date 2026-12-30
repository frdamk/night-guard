from login_guard import check_login

# Test 1: Godkänd IP under natten
log = {
    "time": "02:30",
    "ip": "192.168.1.10",
    "username": "anna"
}

result = check_login(log)

assert "NATTINLOGGNING" in result
assert "OKÄND IP-ADRESS" not in result

print("Test 1 godkänt!")


# Test 2: Okänd IP under dagen
log = {
    "time": "14:00",
    "ip": "192.168.1.50",
    "username": "erik"
}

result = check_login(log)

assert "NATTINLOGGNING" not in result
assert "OKÄND IP-ADRESS" in result

print("Test 2 godkänt!")


# Test 3: Okänd IP under natten
log = {
    "time": "03:15",
    "ip": "192.168.1.50",
    "username": "erik"
}

result = check_login(log)

assert "NATTINLOGGNING" in result
assert "OKÄND IP-ADRESS" in result

print("Test 3 godkänt!")


# Test 4: IP-adress saknas
log = {
    "time": "02:30",
    "ip": "",
    "username": "anna"
}

result = check_login(log)

assert "OGILTIG LOGGRAD" in result

print("Test 4 godkänt!")

# Test 5: Precis före nattgränsens slut
log = {
    "time": "04:59",
    "ip": "192.168.1.10",
    "username": "anna"
}

result = check_login(log)

assert "NATTINLOGGNING" in result

print("Test 5 godkänt!")


# Test 6: Precis vid nattgränsens slut
log = {
    "time": "05:00",
    "ip": "192.168.1.10",
    "username": "anna"
}

result = check_login(log)

assert "NATTINLOGGNING" not in result

print("Test 6 godkänt!")