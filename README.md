Night Guard

Om programmet:

Night Guard är ett Python-program som kontrollerar inloggningar och upptäcker misstänkt aktivitet.

Programmet larmar om:

En inloggning sker mellan 00:00 och 05:00.

En inloggning sker från en IP-adress som inte är godkänd.

Krav:
Python 3
CSV-filen logs.csv

-Starta programmet

-Öppna projektmappen i VS Code.

-Öppna terminalen.

-Kör följande kommando:
python main.py

Programmet läser inloggningarna från logs.csv, kontrollerar dem och visar eventuella varningar i terminalen.

Köra tester
För att köra de automatiska testerna:
python test_login_guard.py

Testerna kontrollerar att programmets funktioner fungerar som de ska.