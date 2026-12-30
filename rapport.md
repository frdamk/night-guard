
Night Guard

Beskrivning

Night Guard är ett Python-program som övervakar inloggningar mellan 00:00 och 05:00.

Programmet läser inloggningsinformation från en CSV-fil och kontrollerar:
Om inloggningen sker under natten.
Om IP-adressen är godkänd.
Om ett larm ska utlösas.

Programmet kan utlösa två olika larm:
NATTINLOGGNING – inloggning mellan 00:00 och 05:00.
OKÄND IP-ADRESS – inloggning från en IP-adress som inte finns i listan över godkända adresser.
Om båda villkoren uppfylls utlöses båda larmen.

Projektets filer:

main.py – startar programmet och visar rapporten.
login_guard.py – innehåller funktionerna för kontrollerna.
logs.csv – innehåller testdata.
test_login_guard.py – innehåller automatiska tester.
rapport.md – dokumentation av projektet.
README.md – instruktioner för hur programmet startas.

Felhantering:

Två typer av fel har testats.
Saknad CSV-fil: programmet visar ett felmeddelande och avslutas korrekt.
Ogiltig loggrad: programmet upptäcker om obligatorisk information saknas och markerar raden som ogiltig.

Programmet fortsätter inte som om kontrollen lyckats när information saknas.



Testning:

Följande har testats manuellt.

Programmet fungerar med vanlig testdata.
Inloggning under natten utlöser larm.
Inloggning från okänd IP-adress utlöser larm.
Inloggning som uppfyller båda villkoren utlöser två larm.
Saknad CSV-fil hanteras korrekt.
Gränsen mellan natt och dag har testats: 04:59 ger larm, 05:00 ger inget nattlarm.

![Test av saknad CSV-fil](night-guard.test.png)

Automatiska tester med assert:
Sex automatiska tester har genomförts.
Godkänd IP under natten.
Okänd IP under dagen.
Okänd IP under natten.
Loggrad där IP-adress saknas.
Inloggning 04:59.
Inloggning 05:00.

Samtliga sex tester passerade.

![Test med asserts](night-guard.assert.test.png)

Efter en ändring i koden kördes testerna igen för att kontrollera att tidigare funktioner fortfarande fungerade.



Resultat

Programmet kunde läsa och kontrollera testdata, upptäcka nattinloggningar och okända IP-adresser samt visa larm i terminalen.

Vid den senaste normala körningen kontrollerades 14 loggrader och 20 varningar hittades. Inga ogiltiga loggrader fanns.

Slutsats

Projektet visar hur Python kan användas för att automatisera grundläggande säkerhetskontroller. Genom funktioner, CSV-hantering, felhantering och automatiska tester har jag byggt ett enkelt verktyg som kan upptäcka misstänkta inloggningar.
