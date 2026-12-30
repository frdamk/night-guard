
Night Guard är ett Python-program som övervakar inloggningar under natten mellan 00:00 och 05:00.

Programmet läser inloggningsinformation från en CSV-fil och kontrollerar:

-Om inloggningen sker under natten.
-Om IP-adressen är godkänd.
-Om ett larm ska utlösas.

Programmet visar larm i terminalen och räknar det totala antalet larm.

Projektet består av:

-main.py – startar programmet.
-login_guard.py – innehåller funktionerna för kontrollerna.
-logs.csv – innehåller testdata.
-README.md – ska innehålla instruktioner för hur programmet startas.