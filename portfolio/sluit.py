#!/usr/bin/env python3
"""Zet een nieuwe versie van het portfolio achter het bestaande slot.

Gebruik:  python3 portfolio/sluit.py pagina.html      nieuwe inhoud versleutelen naar portfolio/index.html
          python3 portfolio/sluit.py --open uit.html  huidige inhoud ontsleutelen, buiten deze repository bewaren

Vraagt het wachtwoord en bewaart het niet. Verandert sleutel.json nooit. Nodig: pip install cryptography
"""
import base64, getpass, hashlib, json, os, re, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

hier = os.path.dirname(os.path.abspath(__file__))
b, u = lambda x: base64.b64encode(x).decode(), base64.b64decode
if len(sys.argv) not in (2, 3): sys.exit(__doc__)
S = json.load(open(os.path.join(hier, 'sleutel.json'), encoding='utf8'))
w = getpass.getpass('Wachtwoord: ').strip()
if S.get('klein'): w = w.lower()
try: sleutel = AESGCM(hashlib.pbkdf2_hmac('sha256', w.encode(), u(S['zout']), S['rondes'], 32)).decrypt(u(S['iv']), u(S['sleutel']), None)
except Exception: sys.exit('Dit wachtwoord klopt niet.')
slot = os.path.join(hier, 'index.html'); h = open(slot, encoding='utf8').read()
m = re.search(r'const D = (\{.*?\});', h); D = json.loads(m.group(1))
if sys.argv[1] == '--open':
    open(sys.argv[2], 'wb').write(AESGCM(sleutel).decrypt(u(D['iv']), u(D['tekst']), None))
else:
    iv = os.urandom(12); t = AESGCM(sleutel).encrypt(iv, open(sys.argv[1], 'rb').read(), None)
    open(slot, 'w', encoding='utf8').write(h[:m.start(1)] + json.dumps({'iv': b(iv), 'tekst': b(t)}) + h[m.end(1):])
print('Klaar.')
