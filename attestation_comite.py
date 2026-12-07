"""Attestations de reconnaissance du Comité d'Organisation (4e édition) + page de remerciement personnelle.

Usage : python3 attestation_comite.py                          -> modèle sans nom (QR vers la page d'exemple)
        python3 attestation_comite.py "M. Prénom NOM" "Mme Prénom NOM" ...
Pour chaque nom : une page merci-<slug>.html (message personnel du Commissaire Général, non listée
sur l'accueil) et une attestation PDF dont le QR ouvre cette page.
Civilité « M. » -> « Cher », « Mme »/« Mlle » -> « Chère ». Le prénom = mots qui ne sont pas en MAJUSCULES.
"""
import html, io, base64, re, sys, unicodedata
from pathlib import Path
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BASE = 'https://azizabdoulsenou-code.github.io/balani-awards/'
ROLE = "MEMBRE DU COMITÉ D'ORGANISATION"
def texte(salut, prenom):
    return (f"{salut} {prenom}, par votre esprit de sacrifice, votre disponibilité et le travail remarquable "
            "que vous avez accompli au sein du Comité d'Organisation, vous avez porté haut la 4ᵉ édition des "
            "Balani Awards. Recevez ma profonde gratitude : ce succès est aussi le vôtre.")
TEMPLATE = (ROOT / 'attestation_template.html').read_text(encoding='utf-8')

def img_src(alt):
    return re.search(r'<img src="([^"]+)" alt="' + re.escape(alt), TEMPLATE).group(1)

def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def parse(nom):
    """'M. Abdoul Aziz SENOU' -> (nom affiché, salutation, prénom)"""
    m = re.match(r'^\s*(M\.|Mr\.?|Monsieur|Mme|Madame|Mlle|Mademoiselle)\s+(.*)$', nom)
    civ, reste = (m.group(1), m.group(2)) if m else ('', nom.strip())
    femme = civ.lower().startswith(('mme', 'madame', 'mlle', 'mademoiselle'))
    prenoms = [w for w in reste.split() if not (w.isupper() and len(w) > 1)] or reste.split()[:1]
    return reste, ('Chère' if femme else 'Cher'), ' '.join(prenoms)

def merci_page(salut, prenom, nom_affiche):
    sig, cachet = img_src('Signature'), img_src("Cachet de l'Association Lonni")
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Merci {e(prenom)} — Balani Awards</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:radial-gradient(120% 70% at 50% 0%,#2a2112 0%,#0d0b08 60%) fixed,#0d0b08;color:#2e271c;font-family:Montserrat,system-ui,sans-serif;min-height:100vh}}
main{{max-width:600px;margin:0 auto;padding:30px 16px 40px}}
.brand{{text-align:center;font-weight:800;letter-spacing:.3em;font-size:15px;color:#d8b45a}}
.brand span{{display:block;font-weight:500;letter-spacing:.4em;font-size:11px;color:#b8ad98;margin-top:4px}}
.medal{{display:block;margin:22px auto 0;width:110px;height:110px}}
.letter{{background:linear-gradient(135deg,#fdf9ef,#f6eedb);border-radius:16px;border-top:6px solid #c9a24b;padding:30px 26px 28px;margin-top:-30px;box-shadow:0 20px 50px rgba(0,0,0,.55)}}
.tag{{display:block;width:max-content;margin:16px auto 0;font-size:11px;font-weight:700;letter-spacing:.16em;color:#1a1408;background:linear-gradient(90deg,#d8b45a,#f0d98f);padding:7px 14px;border-radius:999px}}
h1{{font-family:"Cormorant Garamond",serif;font-weight:600;font-size:clamp(28px,7vw,36px);color:#15120d;margin:22px 0 14px}}
p{{font-size:15.5px;line-height:1.75}} p+p{{margin-top:12px}}
.sign{{margin-top:22px;position:relative;height:120px}}
.sign img.s{{position:absolute;left:-10px;bottom:22px;width:230px}}
.sign img.c{{position:absolute;left:170px;bottom:0;width:115px;transform:rotate(-10deg);opacity:.95}}
.who{{border-top:1px solid #c9a24b;padding-top:8px;max-width:300px}}
.who b{{display:block;font-size:11px;letter-spacing:.22em;color:#8a6a26}}
.who span{{font-weight:600;font-size:14px;color:#15120d}}
footer{{text-align:center;color:#b8ad98;font-size:12px;margin-top:26px;letter-spacing:.08em}}
</style></head><body><main>
<div class="brand">BALANI AWARDS<span>4ᵉ ÉDITION · 2026</span></div>
<svg class="medal" viewBox="-70 -70 140 140" aria-hidden="true"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0d98f"/><stop offset=".5" stop-color="#c9a24b"/><stop offset="1" stop-color="#8a6a26"/></linearGradient></defs>
<circle r="64" fill="url(#g)"/><circle r="47" fill="#0d0b08"/><circle r="42" fill="none" stroke="#c9a24b" stroke-width="1.2"/>
<text y="-10" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="20" fill="#e8cf8a">2026</text>
<rect x="-40" y="-2" width="80" height="20" fill="url(#g)"/><text y="13" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="12" letter-spacing="1.5" fill="#0d0b08">BALANI</text>
<text y="33" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="9" letter-spacing="2" fill="#e8cf8a">AWARDS</text></svg>
<section class="letter">
<span class="tag">MESSAGE PERSONNEL</span>
<h1>{e(salut)} {e(prenom)},</h1>
<p>Au nom des Balani Awards, je tiens à vous adresser, personnellement, mes plus sincères remerciements.</p>
<p>Pendant des semaines, vous avez donné sans compter votre temps, votre énergie et votre talent au sein du Comité d'Organisation. Votre esprit de sacrifice et votre sens du devoir ont été essentiels à la réussite de cette 4ᵉ édition.</p>
<p>Ce succès est aussi le vôtre. Les Balani Awards sont fiers de vous compter parmi les leurs, et je sais pouvoir compter sur vous pour aller encore plus loin.</p>
<p>Avec toute ma gratitude et ma reconnaissance,</p>
<div class="sign"><img class="s" src="{sig}" alt="Signature"><img class="c" src="{cachet}" alt="Cachet"></div>
<div class="who"><b>LE COMMISSAIRE GÉNÉRAL</b><span>Dr Abdoul Rasack TRAORÉ</span></div>
</section>
<footer>Attestation de reconnaissance décernée à {e(nom_affiche)} · © Balani Awards 2026</footer>
</main></body></html>"""

def attestation(nom_affiche, url, name, out_dir, txt):
    q = qrcode.QRCode(error_correction=ERROR_CORRECT_H, box_size=16, border=2)
    q.add_data(url); q.make(fit=True)
    buf = io.BytesIO(); q.make_image(fill_color='#0d0b08', back_color='#fbf6ea').save(buf, 'PNG')
    qr = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()
    t = TEMPLATE.replace('<g transform="translate(205 300)">', '<g transform="translate(200 330) scale(1.55)">')
    t = t.replace('BALANI AWARDS · ÉDITION 2026', 'BALANI AWARDS · 4ᵉ ÉDITION · 2026').replace('DÉCERNÉE AU', 'DÉCERNÉE À')
    t = t.replace('Scannez pour découvrir<br>sa présentation', 'Scannez pour lire<br>votre message personnel')
    nom_html = (html.escape(nom_affiche) if nom_affiche else
                '<span style="display:inline-block;width:500px;border-bottom:2px dotted #c9a24b;height:30px"></span>')
    t = t.replace('white-space: nowrap">{{NOM}}</div>', 'white-space: nowrap">' + nom_html + '</div>')
    t = (t.replace('{{NOMSIZE}}', '29' if len(nom_affiche or '') <= 30 else '25')
          .replace('{{NOM}}', html.escape(nom_affiche or 'membre du Comité'))
          .replace('{{ROLE}}', ROLE).replace('{{TEXTE}}', html.escape(txt)).replace('{{QR}}', qr))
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
    out = ROOT.parent / 'attestations_comite'
    noms = sys.argv[1:]
    if not noms:
        (ROOT / 'merci-exemple.html').write_text(merci_page('Cher', "membre du Comité d'Organisation", 'chaque membre du Comité'), encoding='utf-8')
        print(attestation(None, BASE + 'merci-exemple.html', 'Attestation_Comite_MODELE_sans_nom', out, texte('Cher', "membre du Comité d'Organisation")))
    for n in noms:
        aff, salut, prenom = parse(n)
        slug = 'merci-' + slugify(aff)
        (ROOT / f'{slug}.html').write_text(merci_page(salut, prenom, aff), encoding='utf-8')
        print(attestation(aff, BASE + slug + '.html', 'Attestation_Comite_' + slugify(aff).replace('-', '_'), out, texte(salut, prenom)))
