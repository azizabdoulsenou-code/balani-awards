"""Attestation de reconnaissance pour les membres du Comité d'Organisation (4e édition).

Usage : python3 attestation_comite.py                 -> modèle sans nom
        python3 attestation_comite.py "Nom 1" "Nom 2" -> une attestation par nom
Le code QR pointe vers le dossier Drive des attestations du comité.
"""
import html, io, base64, re, sys, unicodedata
from pathlib import Path
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
QR_URL = 'https://drive.google.com/drive/folders/1EfNTRlDVBlG71TqXF_KHCrcsN4WY_5Uj'
ROLE = "MEMBRE DU COMITÉ D'ORGANISATION"
TEXTE = ("Le Commissaire Général des Balani Awards lui exprime sa profonde gratitude pour son esprit de "
         "sacrifice, sa disponibilité et le travail remarquable accompli au sein du Comité d'Organisation. "
         "Le succès de cette 4ᵉ édition porte aussi sa signature.")

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')

def build(nom, out_dir):
    q = qrcode.QRCode(error_correction=ERROR_CORRECT_H, box_size=16, border=2)
    q.add_data(QR_URL); q.make(fit=True)
    buf = io.BytesIO(); q.make_image(fill_color='#0d0b08', back_color='#fbf6ea').save(buf, 'PNG')
    qr = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()
    t = (ROOT / 'attestation_template.html').read_text(encoding='utf-8')
    # Emblème Balani Awards plus grand et mis en avant
    t = t.replace('<g transform="translate(205 300)">', '<g transform="translate(200 330) scale(1.55)">')
    t = t.replace('BALANI AWARDS · ÉDITION 2026', 'BALANI AWARDS · 4ᵉ ÉDITION · 2026')
    t = t.replace('DÉCERNÉE AU', 'DÉCERNÉE À')
    t = t.replace('Scannez pour découvrir<br>sa présentation', 'Scannez pour retrouver<br>les attestations')
    if nom:
        size = 29 if len(nom) <= 30 else 25
        nom_html = html.escape(nom)
    else:
        size = 29
        nom_html = '<span style="display:inline-block;width:500px;border-bottom:2px dotted #c9a24b;height:30px"></span>'
    t = t.replace('white-space: nowrap">{{NOM}}</div>', 'white-space: nowrap">' + nom_html + '</div>')
    t = (t.replace('{{NOMSIZE}}', str(size))
          .replace('{{NOM}}', html.escape(nom or 'membre du Comité'))
          .replace('{{ROLE}}', ROLE).replace('{{TEXTE}}', html.escape(TEXTE)).replace('{{QR}}', qr))
    name = 'Attestation_Comite_' + (slug(nom) if nom else 'MODELE_sans_nom')
    out_dir.mkdir(parents=True, exist_ok=True)
    src = out_dir / f'{name}.html'; src.write_text(t, encoding='utf-8')
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page(viewport={'width': 1123, 'height': 794})
        pg.goto(src.as_uri()); pg.wait_for_timeout(600)
        pg.screenshot(path=str(out_dir / f'{name}.png'))
        pg.pdf(path=str(out_dir / f'{name}.pdf'), width='1123px', height='794px', print_background=True)
        b.close()
    return out_dir / f'{name}.pdf'

if __name__ == '__main__':
    for n in (sys.argv[1:] or [None]):
        print(build(n, ROOT.parent / 'attestations_comite'))
