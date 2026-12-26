---
name: Stijn Groen
description: Digitaal visitekaartje en portfolio als orderbon uit de drukkerij
colors:
  drukkersgeel: "#F0B400"
  inkt: "#15181A"
  papier: "#FFFFFF"
  akkoord-magenta: "#C4006F"
  lood: "#4A5156"
  invulgrijs: "#5D6468"
  randgrijs: "#7B848B"
  bonlijn: "#B9BEC2"
  toetsgrijs: "#E9ECEE"
  toetsgrijs-ingedrukt: "#D5DADD"
  sleufgrijs: "#3A4046"
  schermzwart: "#050607"
  proces-cyaan: "#00AEEF"
  proces-magenta: "#EC008C"
  proces-geel: "#FFF200"
typography:
  display:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "clamp(52px, min(21.4vw, 17svh - 41px), 84px)"
    fontWeight: 800
    lineHeight: 0.905
    letterSpacing: "-0.032em"
  display-besloten:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "56px"
    fontWeight: 800
    lineHeight: 0.93
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "40px"
    fontWeight: 800
    lineHeight: 1.05
  title:
    fontFamily: "Kop, Arial Narrow, Arial, sans-serif"
    fontSize: "22px"
    fontWeight: 800
    lineHeight: 1.12
  belofte:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.1px"
  body:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.412
  bonregel:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "16px"
    fontWeight: 600
    lineHeight: 1.312
  knop:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "18px"
    fontWeight: 600
  bijschrift:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.267
  stempel:
    fontFamily: "Tekst, Arial Narrow, Arial, sans-serif"
    fontSize: "30px"
    fontWeight: 700
    lineHeight: 1.133
  code:
    fontFamily: "Mono, ui-monospace, Menlo, monospace"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.6
rounded:
  bon: "0px"
  knop: "6px"
  rond: "50%"
spacing:
  tussen: "8px"
  bon: "16px"
  blok: "20px"
  deel: "38px"
components:
  knop-hoofd:
    backgroundColor: "{colors.inkt}"
    textColor: "{colors.papier}"
    typography: "{typography.knop}"
    rounded: "{rounded.knop}"
    padding: "4px 8px"
    height: "56px"
  knop-papier:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    typography: "{typography.knop}"
    rounded: "{rounded.knop}"
    padding: "4px 8px"
    height: "56px"
  knop-lijn:
    textColor: "{colors.inkt}"
    typography: "{typography.knop}"
    rounded: "{rounded.knop}"
    padding: "4px 48px"
    height: "56px"
  knop-lijn-hover:
    backgroundColor: "{colors.inkt}"
    textColor: "{colors.papier}"
  keuze:
    textColor: "{colors.papier}"
    rounded: "{rounded.knop}"
    padding: "4px 8px"
    height: "52px"
  keuze-gekozen:
    backgroundColor: "{colors.drukkersgeel}"
    textColor: "{colors.inkt}"
  station:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    rounded: "{rounded.knop}"
    padding: "0 6px"
    height: "56px"
  station-gekozen:
    backgroundColor: "{colors.inkt}"
    textColor: "{colors.papier}"
  invoerveld:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    rounded: "{rounded.knop}"
    padding: "0 14px"
    height: "52px"
  melding:
    backgroundColor: "{colors.drukkersgeel}"
    textColor: "{colors.inkt}"
    padding: "8px 12px"
  bon:
    backgroundColor: "{colors.papier}"
    textColor: "{colors.inkt}"
    rounded: "{rounded.bon}"
    padding: "14px 16px 16px"
  stempel-akkoord:
    textColor: "{colors.akkoord-magenta}"
    typography: "{typography.stempel}"
    rounded: "{rounded.knop}"
    padding: "4px 12px"
  codeblok:
    backgroundColor: "{colors.schermzwart}"
    textColor: "{colors.papier}"
    typography: "{typography.code}"
    rounded: "{rounded.knop}"
    padding: "12px 14px"
---

# Design System: Stijn Groen

## Overview

**Creative North Star: "De orderbon"**

Elke pagina is een bon die net van de pers rolt. Wit papier ligt op een vol vlak drukkersgeel, de gegevens staan in vaste regels met een dunne lijn ertussen, en onderaan zitten de gaatjes van de afscheurrand. Een stempel zegt hoe het ervoor staat.

De bon is een werkdocument en geen decor. Hij is fris gedrukt, plat en direct leesbaar: grote smalle letters, harde vlakken en geen nep-ouderdom. Wat uit de drukkerij komt, heeft een taak. Regels ordenen gegevens, het stempel meldt een status en de gleuf laat een antwoord naar buiten komen.

De stijl wijst vier richtingen af: de standaard techsite met kleurverlopen en gloed, nostalgisch drukwerk met vergeeld papier en vlekken, het neutrale zakelijke cv, en grapjes die belangrijker worden dan de inhoud.

**Key Characteristics:**
- Wit papier op volle vlakken geel of inkt
- Zeer vette, smalle koppen tegenover een smalle leesletter
- Gegevens als bonregels: links het label, rechts het antwoord
- Rechte bon, licht afgeronde knoppen
- Plat, zonder schaduw
- Eén korte beweging bij binnenkomst: de bon rolt uit, het stempel landt

## Colors

Drie kleuren dragen alles: drukkersgeel, inkt en papier. Magenta is gereserveerd en grijs doet alleen dienst.

### Primary
- **Drukkersgeel** (#F0B400): de ondergrond van de pagina, de gekozen vraag, meldingen, SQL-sleutelwoorden en de browserbalk.

### Secondary
- **Akkoord-magenta** (#C4006F): alleen het stempel Akkoord, zowel de rand als de letters.

### Tertiary
- **Proceskleuren** (#00AEEF, #EC008C, #FFF200): samen met inkt de kleurbalk op de bon. De fabriekstekening gebruikt eigen tinten cyaan, magenta en geel voor haar vlakken.

### Neutral
- **Inkt** (#15181A): tekst, hoofdknoppen, randen, focusrand en de donkere sectie.
- **Papier** (#FFFFFF): bonnen, gewone knoppen, invoervelden en tekst op inkt.
- **Lood** (#4A5156): uitleg op papier en het stempel Besloten.
- **Invulgrijs** (#5D6468): voorbeeldtekst in een leeg veld.
- **Randgrijs** (#7B848B): de rand van niet-gekozen vragen op inkt.
- **Bonlijn** (#B9BEC2): de lijnen tussen bonregels.
- **Toetsgrijs** (#E9ECEE, ingedrukt #D5DADD): de kleine locatieknop op de bon.
- **Sleufgrijs** (#3A4046): de gleuf waar het antwoord uit komt.
- **Schermzwart** (#050607): de achtergrond van het SQL-blok.

### Named Rules
**The Akkoord Rule.** Magenta betekent goedgekeurd en verder niets. De kleurbalk en tekeningen zijn de enige uitzondering; knoppen, links, cijfers, fouten en meldingen krijgen nooit magenta.

**The Volle Vlakken Rule.** Een sectie is helemaal geel of helemaal inkt. Kleur loopt nooit over in een andere kleur.

## Typography

**Display Font:** Kop (Archivo, smal en extra vet), met Arial Narrow en Arial als reserve
**Body Font:** Tekst (Archivo Narrow, 400 tot 700), met Arial Narrow en Arial als reserve
**Label/Mono Font:** Mono (IBM Plex Mono, 400 en 600), met de monospace van het systeem als reserve

De koppen drukken zwaar en compact, de leesletter past veel op een smalle bon. Beide komen uit dezelfde familie, dus het verschil zit in gewicht en formaat. De lettertypen zijn als ingekorte woff2 in de pagina opgenomen; controleer bij nieuwe tekens of die erin zitten.

### Hierarchy
- **Display** (800, clamp(52px, min(21.4vw, 17svh - 41px), 84px), 0.905): de naam op het kaartje. Schaalt mee met breedte en zichtbare hoogte; op laptops tot 104px.
- **Display besloten** (800, 56px, 0.93): de kop van de wachtwoordpagina; 48px op zeer smalle schermen.
- **Headline** (800, 40px, 1.05): sectiekoppen; 36px onder 360px breed en 56px op laptops.
- **Title** (800, 22px, 1.12): de kop op een antwoordbon; 26px op laptops.
- **Belofte** (700, 20px, 1.15): de ene zin onder de naam; 18px tot 24px naar schermbreedte.
- **Body** (400, 17px, 1.412): uitleg bij de stappen; 18px op de wachtwoordpagina en 19px op laptops.
- **Bonregel** (label 400, antwoord 600, 16px, 1.312): alle gegevens op een bon; 18px op laptops.
- **Knop** (600, 18px): knoppen. Vraagknoppen zijn 17px, stations 16px en vet.
- **Bijschrift** (400, 15px, 1.267): uitleg bij een veld of knop. Kleinste maat voor leestekst; alleen de korte hulptekst in de knop zakt onder 360px naar 14px.
- **Stempel** (700, 30px, 1.133): alleen stempels.
- **Code** (400, 13px, 1.6): alleen het SQL-blok, met sleutelwoorden op 600; 16px op laptops.

### Named Rules
**The Gewicht Rule.** Op een bonregel is het label gewoon en het antwoord halfvet. Zo vindt het oog het antwoord zonder extra kleur.

**The Gewone Zin Rule.** Labels en koppen staan in gewone zinnen: nooit in hoofdletters en nooit met extra letterafstand.

## Layout

Op telefoons staat alles in één gecentreerde kolom van maximaal 430px, met 16px ruimte links en rechts. Vanaf 600px breed wordt het kaartje maximaal 484px. De bon begint tegen de bovenrand, zodat hij uit het scherm lijkt te rollen.

Vanaf 1000px staan de bon en de vragen naast elkaar in twee gelijke helften, geel en inkt. Daaronder loopt de fabriek over de volle breedte in 7 om 5 delen, met 72px ertussen en maximaal 1160px breed.

Het ritme is krap binnen een groep en ruim tussen onderdelen: 8px tussen knoppen, 16px binnen de bon, 20px tussen blokken en 38px boven een nieuwe sectie (48px of 72px op laptops). Aanpassingen voor smalle telefoons zitten op 389px, 374px en 359px.

Contact opslaan blijft onder in beeld plakken zolang de bon zichtbaar is. De maten rekenen met svh, zodat de browserbalk niets verbergt.

### Named Rules
**The Duim Rule.** Losse knoppen zijn minstens 52px hoog en hoofdacties 56px. Kleine bediening op de bon en tekstlinks houden een raakvlak van minstens 44px.

## Elevation & Depth

Het systeem is plat: er zijn geen schaduwen. Diepte komt van papier op een vol kleurvlak, van de gaatjes die de ondergrond laten zien en van het antwoord dat onder de gleuf vandaan schuift.

### Shadow Vocabulary
- **Afdekrand** (`box-shadow: 0 0 0 8px #F0B400`): dekt de inhoud af achter de plakkende knoppen. Onzichtbaar op geel en dus geen hoogte-effect.
- **Foutrand** (`box-shadow: 0 0 0 3px #F0B400`): gele rand om een ongeldig invoerveld.

### Named Rules
**The Plat Papier Rule.** Een bon ligt op de ondergrond en zweeft er niet boven. Een vage schaduw onder een bon of knop is fout.

## Shapes

Papier is recht en bediening is licht afgerond. Bonnen hebben scherpe hoeken (0px), en knoppen, velden, stempels en het SQL-blok hebben 6px. Rond is er alleen voor de foto, de gaatjes en de stapnummers.

Onder aan een bon zitten dertien gaatjes van 12px in de kleur van de ondergrond. Lijnen hebben vaste diktes: 1px tussen bonregels, 1,5px om vraagknoppen en stapnummers, 2px om velden en lijnknoppen, 3px om stempels en als focusrand.

Alleen stempels staan scheef: -9 graden op het kaartje en -7 graden op de wachtwoordpagina. Ze steken over de rechterrand van de bon.

De fabriekstekening is isometrisch, met drie platte tinten per blok en zonder verloop.

## Components

### Buttons
Stevige toetsen: vol, plat en groot genoeg voor een duim.
- **Shape:** licht afgerond (6px), minstens 56px hoog, tekst gecentreerd.
- **Hoofdknop:** wit op inkt. Contact opslaan loopt boven over twee kolommen, met een korte hulptekst eronder.
- **Papierknop:** inkt op wit, voor gelijkwaardige acties zoals LinkedIn, Bellen en Mailen.
- **Lijnknop:** doorzichtig met een rand van 2px inkt en een pijl rechts, voor Bekijk mijn projecten.
- **Mailknop:** inkt op geel, 24px vet, alleen in de donkere sectie bij de hulpvraag.
- **States:** ingedrukt zakt de dekking naar 75%. De lijnknop vult bij hover en indrukken met inkt; bij hover schuift de pijl 4px in 0,15 seconde. Focus is een rand van 3px in inkt, of wit op de donkere sectie. Uitgeschakeld is 60% dekking.

### Chips
Keuzes werken als één groep, ook met de pijltjestoetsen.
- **Vragen:** op inkt, doorzichtig met een grijze rand. De gekozen vraag wordt helemaal geel met inkt.
- **Stations:** wit op geel, met een rond stapnummer boven de naam. Het gekozen station wordt helemaal inkt, en hetzelfde nummer licht op in de tekening.

### Cards / Containers
De bon is de enige kaart in het systeem.
- **Corner Style:** scherp (0px), met gaatjes langs de onderkant.
- **Background:** papier op geel of inkt.
- **Shadow Strategy:** geen; zie Elevation & Depth.
- **Border:** alleen 1px bonlijnen tussen de regels.
- **Internal Padding:** 14px 16px 16px; op laptops 20px 32px 24px.
- **Kopregel:** links het soort bon, rechts een nummer of aantal, 16px halfvet.

### Inputs / Fields
- **Op de bon:** het veld Waar is een gewone bonregel zonder rand, minstens 44px hoog, met de locatieknop rechts.
- **Los veld:** wit met een rand van 2px inkt, 6px afgerond en 52px hoog. Wachtwoorden staan in monospace.
- **Focus:** de algemene focusrand van 3px inkt.
- **Error:** gele rand van 3px om het veld en een geel vlak met een vette melding eronder.

### Stempel
Het stempel meldt een status in één woord. Akkoord is magenta; Besloten is lood. Het landt één keer, van groot naar normaal, in 0,3 tot 0,35 seconde.

### Antwoordbon
Een antwoord schuift uit een grijze gleuf van 10px hoog, in 0,45 seconde. Het gewone antwoord staat eerst; de databasecode volgt eronder als bijvangst.

### Fabriek
Een isometrische hal met vijf genummerde stations langs een lopende band. Het pak op de band beweegt mee met het gekozen station.

## Do's and Don'ts

### Do:
- **Do** begin een nieuwe pagina met een bon: kopregel, grote kop, bonregels en gaatjes onderaan.
- **Do** bewaar magenta (#C4006F) voor het stempel Akkoord.
- **Do** toon fouten en meldingen in drukkersgeel (#F0B400) met inkt (#15181A) en een duidelijke zin.
- **Do** maak een gekozen knop helemaal gevuld, zodat de keuze ook zonder kleur te zien is.
- **Do** laat tekst en knoppen meegroeien met grotere letters: gebruik minimale hoogtes en regelhoogtes zonder eenheid.
- **Do** zet animaties uit bij prefers-reduced-motion.

### Don't:
- **Don't** gebruik kleurverlopen, gloed, zwevende kaarten of paarse AI-stijl.
- **Don't** maak het papier oud: geen vergeeld papier, vlekken of versleten letters.
- **Don't** val terug op een neutraal, grijsblauw cv.
- **Don't** voeg cartooneske effecten of grapjes toe die de inhoud in de weg zitten.
- **Don't** zet iets anders dan een stempel scheef.
- **Don't** rond de hoeken van een bon af.
- **Don't** gebruik monospace als decoratie; het is voor code en wachtwoorden.
