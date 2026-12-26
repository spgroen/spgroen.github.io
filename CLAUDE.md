# Visitekaartje en portfolio

Deze repository is openbaar. Zet er nooit een wachtwoord, sleutel of leesbare portfolio-inhoud in.

## Portfolio achter een wachtwoord

- `portfolio/index.html` bevat de wachtwoordpagina en de versleutelde inhoud (`const D = {iv, tekst}`).
- `portfolio/sleutel.json` bevat de sleutel van die inhoud, zelf versleuteld met het wachtwoord van Stijn. **Pas dit bestand nooit aan.** Stijn wijzigt het zelf via `/portfolio/wachtwoord/`.
- Versleutel de inhoud nooit rechtstreeks met een wachtwoord. Dan werkt het wachtwoord dat Stijn heeft ingesteld niet meer.
- Inhoud bijwerken: `python3 portfolio/sluit.py pagina.html`. Stijn typt daarbij zelf zijn wachtwoord. Vraag er niet om in de chat.
- Haal voor elke push eerst `origin/main` op. Er werken meerdere sessies aan deze pagina's.
