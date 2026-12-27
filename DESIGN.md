---
name: Stijn Groen
description: Digitaal visitekaartje en portfolio als orderbon uit de drukkerij
colors:
  drukkersgeel: "#F0B400"
  inkt: "#15181A"
  papier: "#FFFFFF"
  akkoord-magenta: "#C4006F"
  proces-cyaan: "#00AEEF"
  proces-magenta: "#EC008C"
  proces-geel: "#FFF200"
  gespreksblauw: "#D5E0E8"
  wandgrijs: "#E4E9EC"
  toetsgrijs: "#E9ECEE"
  bonlijn: "#B9BEC2"
  randgrijs: "#7B848B"
  lood: "#4A5156"
  demo-groen: "#113037"
  schermzwart: "#050607"
typography:
  titel:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "min(3.5rem, 14.2vw)"
    fontWeight: 800
    lineHeight: 0.94
    letterSpacing: "-0.02em"
  kop1:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "2.5rem"
    fontWeight: 800
    lineHeight: 1
  kop2:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "1.875rem"
    fontWeight: 800
    lineHeight: 1.05
  kop3:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 800
    lineHeight: 1.12
  tekst:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "1.1875rem"
    fontWeight: 400
    lineHeight: 1.4
  knop:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 600
    lineHeight: 1.2
  klein:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.35
  stempel:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 700
    lineHeight: 1.4
  code:
    fontFamily: "IBM Plex Mono, ui-monospace, Menlo, monospace"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
rounded:
  bon: "0px"
  knop: "6px"
  rond: "50%"
spacing:
  tussen: "8px"
  bon: "16px"
  rand: "48px"
  rand-laptop: "72px"
components:
  knop-hoofd:
    backgroundColor: "{colors.inkt}"
    textColor: "{colors.papier}"
    typography: "{typography.knop}"
    rounded: "{rounded.knop}"
    padding: "8px 24px"
    height: "56px"
  knop-tweede:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    typography: "{typography.knop}"
    rounded: "{rounded.knop}"
    padding: "8px 24px"
    height: "56px"
  keuze:
    textColor: "{colors.inkt}"
    rounded: "{rounded.knop}"
    padding: "4px 12px"
    height: "48px"
  keuze-gekozen:
    backgroundColor: "{colors.inkt}"
    textColor: "{colors.papier}"
  strook:
    backgroundColor: "{colors.toetsgrijs}"
    textColor: "{colors.inkt}"
    rounded: "{rounded.bon}"
    height: "52px"
  strook-gekozen:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
  bon:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    rounded: "{rounded.bon}"
    padding: "12px 16px"
  stempel-akkoord:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.akkoord-magenta}"
    typography: "{typography.stempel}"
    rounded: "{rounded.knop}"
    padding: "0 10px"
  projectregel:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    rounded: "{rounded.bon}"
  verdieping:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    padding: "12px 16px"
    height: "80px"
---

# Design System: Stijn Groen

## Overview

**Creative North Star: "De orderbon"**

Elke pagina is een bon die net van de pers rolt. Wit papier ligt op een vol vlak drukkersgeel, de gegevens staan in vaste regels met een dunne lijn ertussen, en een stempel zegt hoe het ervoor staat.

De bon is een werkdocument en geen decor. Hij is fris gedrukt, plat en direct leesbaar: grote smalle letters, harde vlakken en geen nep-ouderdom. Wat uit de drukkerij komt, heeft een taak. Een perforatie laat zien dat je iets kunt losscheuren, een stempel meldt een status en een lege plek vraagt om een antwoord.

Het kaartje past in één scherm. Het portfolio geeft elk project een eigen vorm die alleen bij die inhoud past. De stijl wijst vier richtingen af: de standaard techsite met kleurverlopen en gloed, nostalgisch drukwerk met vergeeld papier en vlekken, het neutrale zakelijke cv, en grapjes die belangrijker worden dan de inhoud.

**Key Characteristics:**
- Wit papier op volle vlakken geel, inkt of lichtgrijs
- Zeer vette, smalle koppen tegenover een smalle leesletter
- Gegevens als bonregels: links het label, rechts het antwoord
- Rechte bon, licht afgeronde knoppen
- Plat, zonder schaduw
- Eén vorm per project, en die vorm kun je bedienen

## Colors

Drukkersgeel, inkt en papier dragen alles. De proceskleuren uit de drukpers horen bij de projecten, en magenta op een stempel betekent akkoord.

### Primary
- **Drukkersgeel** (#F0B400): de ondergrond van kaartje, orderboek en projectopening. In een vorm of demo betekent geel: let op, of hier wacht iets.

### Secondary
- **Akkoord-magenta** (#C4006F): alleen het stempel Akkoord, zowel de rand als de letters.

### Tertiary
- **Proceskleuren** (#00AEEF, #EC008C, #FFF200): de vaste kleuren van project 1, 2 en 3. Project 4 is inkt.
- **Gespreksblauw** (#D5E0E8): de kleur van project 5 en de ondergrond van het gesprek.

### Neutral
- **Inkt** (#15181A): tekst, hoofdknoppen, randen, focusrand en donkere secties.
- **Papier** (#FFFFFF): bonnen, tweede knoppen, projectregels en de verdieping.
- **Wandgrijs** (#E4E9EC): ondergrond van het wandbord en de sorteerbakken.
- **Toetsgrijs** (#E9ECEE): stroken die niet gekozen zijn en de locatieknop.
- **Bonlijn** (#B9BEC2): lijnen tussen bonregels.
- **Randgrijs** (#7B848B): randen van keuzeknoppen, perforaties en het lege stempelvak.
- **Lood** (#4A5156): uitleg op papier en tekst in een leeg vak.
- **Demo-groen** (#113037): de kop en gekozen knoppen in de voorbeeldprogramma's.
- **Schermzwart** (#050607): codeblokken.

### Named Rules
**The Akkoord Rule.** Het stempel Akkoord is altijd en alleen akkoord-magenta (#C4006F). Knoppen, links, cijfers en meldingen krijgen die kleur nooit. Projectkleur 2 is het lichtere proces-magenta (#EC008C) met cijfers in inkt.

**The Volle Vlakken Rule.** Een sectie heeft één volle kleur. Kleur loopt nooit over in een andere kleur.

**The Eén Zwarte Knop Rule.** Op een scherm is hooguit één hoofdactie zwart gevuld. Een gekozen strook hoort bij het papier en is dus wit met een streep van 5px inkt.

## Typography

**Display Font:** Kop (Archivo, smal en extra vet), met Arial Narrow en Arial als reserve
**Body Font:** Tekst (Archivo Narrow, 400 tot 700), met Arial Narrow en Arial als reserve
**Label/Mono Font:** IBM Plex Mono (400 en 600), met de monospace van het systeem als reserve

De koppen drukken zwaar en compact, de leesletter past veel op een smalle bon. Alle maten staan in rem, zodat ze meegroeien met de letterinstelling van de bezoeker. De lettertypen zijn als ingekorte woff2 in de pagina opgenomen; controleer bij nieuwe tekens of die erin zitten.

### Hierarchy
- **Titel** (800, min(3.5rem, 14.2vw), 0.94): de naam van een pagina; 6rem op laptops. De naam op het kaartje schaalt mee met de schermhoogte.
- **Kop 1** (800, 2.5rem, 1): de kop van een vorm, demo of afsluiting; 3.5rem op laptops.
- **Kop 2** (800, 1.875rem, 1.05): sectiekoppen; 2.5rem op laptops.
- **Kop 3** (800, 1.375rem, 1.12): projectregels, antwoorden en verdieping.
- **Tekst** (400, 1.1875rem, 1.4): lopende tekst, maximaal ongeveer 50 tekens breed. Op het kaartje 1.0625rem.
- **Knop** (600, 1.125rem, 1.2): knoppen en tekstlinks.
- **Klein** (400, 1rem, 1.35): bonregels en uitleg. Op het kaartje is 0.9375rem de ondergrens.
- **Stempel** (700, 1.375rem, 1.4): grote stempels; kleine stempels zijn 1rem.
- **Code** (400, 1rem, 1.6): alleen voor code.

### Named Rules
**The Gewicht Rule.** Op een bonregel is het label gewoon en het antwoord halfvet. Zo vindt het oog het antwoord zonder extra kleur.

**The Gewone Zin Rule.** Labels en koppen staan in gewone zinnen: nooit in hoofdletters en nooit met extra letterafstand.

## Layout

Het kaartje is één kolom van maximaal 462px. Vier panelen delen dezelfde plek, dus er verspringt niets als je van strook wisselt. De stroken en Contact opslaan blijven samen onder in beeld. Vanaf 900px staat links wie Stijn is en rechts het gekozen paneel.

Het portfolio is maximaal 1160px breed, met 16px ruimte links en rechts. Vanaf 900px wordt het tweekoloms. Elk project heeft dezelfde volgorde: vaste balk, opening in ongeveer één scherm, eigen vorm, demo, verdieping en contact. Een sectie heeft 48px ruimte boven en onder, op laptops 72px.

Het ontwerp werkt vanaf 320px breed. Op lage schermen (tot 480px hoog) blijft er niets plakken.

### Named Rules
**The Duim Rule.** Hoofdacties zijn minstens 56px hoog en keuzeknoppen 44 tot 52px. Tekstlinks houden een raakvlak van minstens 44px.

**The Zelfde Plek Rule.** Terug, herladen en wisselen brengen je terug waar je was. Een wissel op hetzelfde scherm verschuift niets.

## Elevation & Depth

Het systeem is plat: er zijn geen schaduwen. Diepte komt van papier op een vol kleurvlak, van perforaties en van dingen die echt bewegen, zoals een briefje dat in een bak valt.

### Named Rules
**The Plat Papier Rule.** Een bon ligt op de ondergrond en zweeft er niet boven. Een vage schaduw onder een bon of knop is fout.

## Shapes

Papier is recht en bediening is licht afgerond. Bonnen, stroken, bakken en projectregels hebben scherpe hoeken (0px). Knoppen en stempels hebben 6px. Rond is er alleen voor de foto, de gaatjes en de nummers in de fabriek.

Een stippellijn heeft altijd een betekenis: hier kun je scheuren, hier komt nog iets, of dit is nog niet bewezen. Lijnen hebben vaste diktes: 1px tussen bonregels, 1,5px om keuzeknoppen, 2px bij stippellijnen en kaders, 3px om grote stempels, bakken en als focusrand.

Alleen stempels staan scheef, altijd -7 graden.

## Components

### Buttons
Stevige toetsen: vol, plat en groot genoeg voor een duim.
- **Hoofdknop:** wit op inkt, minstens 56px hoog, 6px afgerond.
- **Tweede knop:** inkt op wit met een rand van 1,5px inkt.
- **Keuzeknop:** doorzichtig met een grijze of zwarte rand; gekozen wordt hij helemaal inkt. Een groep werkt als één geheel, ook met de pijltjestoetsen.
- **Focus:** een rand van 3px in inkt, of wit op een donkere ondergrond.

### Stroken
Vier scheurstroken onder aan het kaartje: Gegevens, Vragen, Werkwijze en Projecten. Niet gekozen is toetsgrijs met een perforatie erboven. Gekozen is wit, zit vast aan het papier, zakt 4px en krijgt een streep van 5px inkt.

### Stempel
Meldt een status in één of twee woorden. Akkoord is magenta; alle andere woorden zijn grijs. Op het kaartje staat eerst een leeg, gestippeld vak met "Stempel volgt". Na Contact opslaan landt Akkoord in 0,35 seconde. Akkoord staat alleen op iets wat af is; anders staat er Loopt, Te weinig of Nog open.

### Projectregel
Een nummer in de projectkleur, de titel, wat het opleverde, de stand en een kleine tekening van de vorm.

### Vaste balk
Drukkersgeel, 54px hoog, met een lijn van 2px inkt eronder: terug naar de projecten, het nummer en links naar demo, uitleg en contact. Hij past op één regel vanaf 320px.

### Vormen
Elk project heeft er één, en geen twee werken hetzelfde.
- **Weekstrook:** tien weken in staven; je loopt van proef 1 naar straks.
- **Spoor:** elk uur is even lang (2.25rem). Kiezen vouwt de wachttijd open.
- **Wandbord:** schermen aan een wand; wat niemand opent, valt eraf.
- **Sorteerbakken:** een briefje valt in een bak en springt over als er meer bekend is.
- **Gesprek:** je vraag is een zwarte regel, het antwoord een geperforeerd bonnetje.

### Verdieping
Een witte regel van minstens 80px met een titel, een korte uitleg en een plus. Klapt ter plekke open.

### Voorbeeldprogramma
De demo's hebben een eigen, rustige vormgeving met demo-groen, 8px afgeronde kaders en het label "Verzonnen data".

## Do's and Don'ts

### Do:
- **Do** geef een nieuw project een eigen vorm die iets laat ervaren wat tekst niet kan.
- **Do** begin elk project met Gebouwd, Resultaat, Nog open, Mijn rol en Gemaakt met.
- **Do** bewaar akkoord-magenta (#C4006F) voor het stempel Akkoord.
- **Do** zet bij verzonnen cijfers dat ze verzonnen zijn.
- **Do** gebruik rem voor letters en voor vakken waar tekst in moet passen.
- **Do** zet animaties uit bij prefers-reduced-motion en laat ze stoppen zodra de bezoeker zelf scrolt.

### Don't:
- **Don't** gebruik kleurverlopen, gloed, zwevende kaarten of paarse AI-stijl.
- **Don't** maak het papier oud: geen vergeeld papier, vlekken of versleten letters.
- **Don't** val terug op een neutraal, grijsblauw cv.
- **Don't** voeg cartooneske effecten of grapjes toe die de inhoud in de weg zitten.
- **Don't** zet iets anders dan een stempel scheef.
- **Don't** geef twee projecten dezelfde vorm of hetzelfde rijtje onderdelen om het rijtje.
- **Don't** gebruik een stippellijn als versiering.
