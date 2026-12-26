# Product

<!-- impeccable:product-schema 1 -->

<!-- Dit bestand staat in een openbare repo. Zet hier geen contactgegevens, wachtwoorden of inhoud van het besloten portfolio in. -->

## Platform

web

## Users

Mensen die Stijn Groen ontmoeten en daarna zijn NFC-kaart of QR-code scannen, meestal op hun eigen telefoon en tijdens of vlak na het gesprek. Ze willen onthouden wie hij is, zijn gegevens bewaren en snel zien wat hij doet.

## Product Purpose

Een digitaal visitekaartje met een besloten portfolio. Drie uitkomsten tellen samen als succes, zonder vaste rangorde:

- de bezoeker slaat het contact op;
- de bezoeker bekijkt het portfolio, zo nodig na het aanvragen van het wachtwoord;
- de bezoeker begint een gesprek: mailen, bellen of een vraag stellen.

## Positioning

Het kaartje legt de ontmoeting zelf vast. Datum en tijd van de scan staan op de bon. De datum en, als de bezoeker die invult, de plek komen in de notitie bij het opgeslagen contact.

## Operating Context

- Ingang: `/nfc/` stuurt de NFC-kaart en QR-code door. Alleen het adres in dat bestand bepaalt de bestemming.
- `/` is het visitekaartje en `/portfolio/` de besloten pagina.
- Een plek kan vooraf worden meegegeven met `?waar=`.
- Gebruik op telefoons (iOS en Android) en op laptops, met een eigen indeling voor laptops.

## Capabilities and Constraints

- Statische HTML met CSS en JavaScript in de pagina zelf, zonder buildstap, op GitHub Pages.
- Contact opslaan werkt met een vCard. Voor elke dag van 26 december 2026 tot en met 31 december 2029 staat er een bestand in `contact/`; daarbuiten geldt het algemene bestand. Is er een plek ingevuld, dan maakt de browser de vCard.
- Wijzigen de contactgegevens, dan moeten zowel de bestanden in `contact/` als de code in `index.html` mee.
- Locatie is optioneel. De bezoeker krijgt eerst uitleg. PDOK zoekt de plaatsnaam op bij afgeronde coördinaten en werkt alleen voor Nederland; zelf typen kan altijd.
- Het portfolio wordt versleuteld gepubliceerd en opent met een wachtwoord dat Stijn zelf geeft. De onversleutelde versie hoort niet in deze repo.
- De portfolioknop kent drie standen: besloten, open en uit.
- De pagina's staan op `noindex, nofollow`.
- Vaste termen: orderbon, orderboek, order, oplage, akkoord.

Nog niet besloten: of en wanneer het portfolio openbaar wordt.

## Brand Commitments

- Naam en functie: Stijn Groen, Operational Data & AI Solutions Analyst bij Simian B.V.
- Taal: Nederlands, in de ik-vorm, met je en jij.
- Bestaande identiteit: het kaartje is een orderbon uit de drukkerij, het portfolio een orderboek.

## Evidence on Hand

- Openbare teksten over werkwijze, werk en loopbaan in `index.html`.
- Foto van Stijn in de pagina's en in de vCards.
- Vijf projecten in het besloten portfolio.
- Er zijn geen aanbevelingen, klantcitaten of resultaatcijfers vastgelegd. Verzin die niet.

## Product Principles

1. Contact opslaan, portfolio en gesprek blijven alle drie makkelijk te vinden; de ene route verdringt de andere niet.
2. Het kaartje werkt meteen, ook zonder locatie, wachtwoord of uitleg vooraf.
3. Vraag de bezoeker alleen om gegevens die het contact bruikbaarder maken, en leg eerst uit wat ermee gebeurt.
4. Wat besloten is, blijft besloten: niets uit het portfolio komt onversleuteld in de repo of op het kaartje.

## Accessibility & Inclusion

Er is geen formele norm gekozen. Deze bestaande voorzieningen moeten behouden blijven: minder beweging als de bezoeker dat instelt, tekst en knoppen die meegroeien met grotere letters, bediening van de keuzeknoppen met pijltjestoetsen, een zichtbare focusrand en meldingen voor schermlezers.
