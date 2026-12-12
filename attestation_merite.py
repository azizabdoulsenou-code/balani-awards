"""Attestations de MÉRITE (fidélité depuis la 1re édition) + page avec photo et message du Commissaire Général.

Usage : python3 attestation_merite.py   (la liste est dans MERITE ci-dessous)
Photo : merite-<slug>.jpg à la racine. Page : merite-<slug>.html (non listée sur l'accueil).
"""
import base64, html, io
from pathlib import Path
from PIL import Image
import attestation_comite as ac

ROOT = Path(__file__).resolve().parent
MERITE = [  # (civilité + nom affiché, photo)
    ("M. Al-hoéni Luther Meshak BOLY", "merite-luther-boly.jpg"),
    ("M. Hamed Baki DIANÉ", "merite-hamed-baki-diane.jpg"),
    ("M. Abdoul Aziz SENOU", "merite-abdoul-aziz-senou.jpg"),
    # 12/12 : accompagnement multiple depuis la 1re édition (texte « multiple »), pas de photo fournie
    dict(nom="Association Woka Kuma", photo=None, accord="s",
         salutation="Chers membres de l'Association Woka Kuma",
         role="WOKA KUMA FESTIVAL (BERLIN – BURKINA)<br>" + "AU SERVICE DU RAYONNEMENT DE LA CULTURE BURKINABÈ",
         fonction="Woka Kuma Festival (Berlin – Burkina)",
         texte=("Chers membres de l'Association Woka Kuma, à travers le Woka Kuma Festival (Berlin – Burkina) et "
                "toutes vos actions pour mettre en lumière nos artistes et nos acteurs culturels, vous faites rayonner "
                "la culture burkinabè bien au-delà de nos frontières. Recevez ma plus profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, je tiens à vous adresser nos plus vives félicitations et notre profonde gratitude.",
             "À travers le Woka Kuma Festival, qui relie Berlin et le Burkina Faso, vous offrez à nos artistes et à nos acteurs culturels une scène et une visibilité qui dépassent nos frontières.",
             "Par toutes les actions que vous menez pour mettre en lumière les talents burkinabè, vous contribuez avec force au rayonnement de notre culture dans le monde. Votre engagement est un exemple et une fierté pour nous tous.",
             "Les Balani Awards sont honorés de vous compter à leurs côtés, et vous remercient pour l'accompagnement fidèle que vous leur apportez depuis la première édition.",
             "Cette attestation de mérite n'est qu'un modeste témoignage de notre reconnaissance. Du fond du cœur, merci.",
         ]),
    dict(nom="M. Omar PARE", photo=None, multiple=True, fonction="dit « Le Monument »",
         role="DIT « LE MONUMENT »<br>" + "FIDÈLE ACTEUR DES BALANI AWARDS · DE LA 1ʳᵉ À LA 4ᵉ ÉDITION"),
    dict(nom="M. Dramane TRAORÉ", photo=None, multiple=True, fonction="dit « Paolo »",
         role="DIT « PAOLO »<br>" + "FIDÈLE ACTEUR DES BALANI AWARDS · DE LA 1ʳᵉ À LA 4ᵉ ÉDITION"),
    dict(nom="Mme Mawa TRAORÉ", photo=None, accord="e", multiple=True, fonction="PDG Restaurant Cactus Atiéké Super",
         role="PDG RESTAURANT CACTUS ATIÉKÉ SUPER<br>" + "FIDÈLE ACTRICE DES BALANI AWARDS · DE LA 1ʳᵉ À LA 4ᵉ ÉDITION"),
    dict(nom="M. Drissa BARRO", photo=None, multiple=True),
    # 12/12 (2) : mérite « engagement » (sans affirmer « depuis la 1re édition »), pas de photo
    dict(nom="M. Gaoussou ZALA", photo=None, style="engagement"),
    dict(nom="M. Aziz BARRO", photo=None, style="engagement", fonction="PDG Pek Drink",
         role="PDG PEK DRINK<br>ENGAGÉ POUR LA RÉUSSITE DES BALANI AWARDS · 4ᵉ ÉDITION"),
    dict(nom="M. Alou FOFANA", photo=None, style="engagement"),
    dict(nom="Orodara TV", photo=None, style="engagement", salutation="Chère équipe d'Orodara TV",
         role="ENGAGÉE POUR LA RÉUSSITE DES BALANI AWARDS · 4ᵉ ÉDITION"),
    dict(nom="M. Emanuel KONATE", photo=None, style="engagement",
         fonction="Président de la Délégation Spéciale de la commune d'Orodara",
         salutation="Camarade Président de la Délégation Spéciale",
         role="PRÉSIDENT DE LA DÉLÉGATION SPÉCIALE DE LA COMMUNE D'ORODARA<br>ENGAGÉ POUR LA RÉUSSITE DES BALANI AWARDS · 4ᵉ ÉDITION"),
    dict(nom="M. Saïdou SAKIRA", photo=None, style="engagement",
         fonction="Haut-Commissaire de la province du Kénédougou",
         salutation="Camarade Haut-Commissaire",
         role="HAUT-COMMISSAIRE DE LA PROVINCE DU KÉNÉDOUGOU<br>ENGAGÉ POUR LA RÉUSSITE DES BALANI AWARDS · 4ᵉ ÉDITION"),
    dict(nom="M. Abdoul Karim DIASSO", photo=None, style="engagement"),
    dict(nom="M. Luc BAMBARA", photo=None, style="engagement", fonction="Promoteur du Festival Voix du Faso au Canada",
         role="PROMOTEUR DU FESTIVAL VOIX DU FASO AU CANADA<br>" + "ENGAGÉ POUR LA RÉUSSITE DES BALANI AWARDS · 4ᵉ ÉDITION"),
    dict(nom="M. Mahamadou ZOUGOURI", photo=None,
         salutation="Camarade DG BTIS IMMO INTERNATIONAL",
         fonction="DG BTIS IMMO INTERNATIONAL · Partenaire traditionnel des Balani Awards",
         role="DG BTIS IMMO INTERNATIONAL<br>" + "PARTENAIRE TRADITIONNEL DES BALANI AWARDS · DEPUIS LA 1ʳᵉ ÉDITION",
         texte=("Camarade DG BTIS IMMO INTERNATIONAL, partenaire traditionnel des Balani Awards depuis la première "
                "édition, vous nous avez accompagnés avec une fidélité constante, édition après édition, jusqu'à "
                "cette 4ᵉ. Pour cet engagement rare, recevez ma plus profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, ainsi qu'à BTIS IMMO INTERNATIONAL, nos plus sincères remerciements.",
             "Depuis la toute première édition, BTIS IMMO INTERNATIONAL se tient aux côtés des Balani Awards. Édition après édition, votre accompagnement ne s'est jamais démenti, et vous êtes devenus un partenaire traditionnel de notre aventure.",
             "Une telle fidélité est rare. Elle témoigne d'une confiance profonde dans notre vision, et une part de chacune de nos réussites, jusqu'à cette 4ᵉ édition, vous revient.",
             "Cette attestation de mérite est le témoignage de notre profonde reconnaissance. Les Balani Awards forment le vœu que ce partenariat se poursuive et se renforce lors des prochaines éditions.",
         ],
         cloture="Veuillez agréer, Camarade DG, l'expression de ma haute considération et de ma profonde gratitude."),
    dict(nom="Dr Yacouba GUIBO", photo=None,
         salutation="Camarade Fondateur du Complexe Scolaire TOULO",
         fonction="Fondateur du Complexe Scolaire TOULO à Tougan · Partenaire traditionnel des Balani Awards",
         role="FONDATEUR DU COMPLEXE SCOLAIRE TOULO À TOUGAN<br>" + "PARTENAIRE TRADITIONNEL DES BALANI AWARDS · DEPUIS LA 1ʳᵉ ÉDITION",
         texte=("Camarade Fondateur du Complexe Scolaire TOULO, partenaire traditionnel des Balani Awards depuis la "
                "première édition, vous nous avez accompagnés avec une fidélité constante, édition après édition, "
                "jusqu'à cette 4ᵉ. Pour cet engagement rare, recevez ma plus profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, ainsi qu'au Complexe Scolaire TOULO, nos plus sincères remerciements.",
             "Depuis la toute première édition, vous vous tenez aux côtés des Balani Awards. Édition après édition, votre accompagnement ne s'est jamais démenti, et vous êtes devenu un partenaire traditionnel de notre aventure.",
             "Une telle fidélité est rare. Elle témoigne d'une confiance profonde dans notre vision, et une part de chacune de nos réussites, jusqu'à cette 4ᵉ édition, vous revient.",
             "Cette attestation de mérite est le témoignage de notre profonde reconnaissance. Les Balani Awards forment le vœu que ce partenariat se poursuive et se renforce lors des prochaines éditions.",
         ],
         cloture="Veuillez agréer, Camarade Fondateur, l'expression de ma haute considération et de ma profonde gratitude."),
]
ROLE_ENGAGEMENT = "ENGAGÉ POUR LA RÉUSSITE DES BALANI AWARDS · 4ᵉ ÉDITION"
ROLE = "FIDÈLE ACTEUR DES BALANI AWARDS · DE LA 1ʳᵉ À LA 4ᵉ ÉDITION"

def texte(salut, prenom):
    return (f"{salut} {prenom}, dès la première édition, vous avez cru aux Balani Awards, et vous ne les avez "
            "jamais quittés. Édition après édition, jusqu'à cette 4ᵉ, votre fidélité et votre dévouement ont "
            "porté ce rêve. Pour cet engagement rare, recevez ma plus profonde gratitude.")

MERITE_PARAS = [
    "Il y a quatre éditions, les Balani Awards n'étaient encore qu'un rêve. Vous avez fait partie de ceux qui y ont cru dès le premier jour.",
    "Depuis la première édition, vous avez répondu présent à chaque étape, dans les moments d'enthousiasme comme dans les moments difficiles. Quand d'autres auraient pu se lasser, vous êtes resté. Vous n'avez jamais lâché.",
    "Quatre éditions plus tard, les Balani Awards ont grandi, et une part de ce chemin porte votre empreinte. Votre fidélité, votre loyauté et votre dévouement sont un exemple pour toute l'équipe.",
    "Cette attestation de mérite n'est qu'un modeste témoignage de tout ce que nous vous devons. Du fond du cœur, merci.",
]

def texte_multiple(sal):
    return (f"{sal}, dès la première édition, vous avez accompagné les Balani Awards de multiples façons, et vous "
            "ne les avez jamais quittés. Édition après édition, jusqu'à cette 4ᵉ, votre fidélité et votre engagement "
            "ont porté ce rêve. Recevez ma plus profonde gratitude.")

def texte_engagement(sal):
    return (f"{sal}, par votre engagement, votre disponibilité et votre accompagnement sous de multiples formes, "
            "vous avez apporté une contribution remarquable à la réussite des Balani Awards, et tout "
            "particulièrement de cette 4ᵉ édition. Recevez ma plus profonde gratitude.")

PARAS_ENGAGEMENT = [
    "Au nom du Commissariat Général des Balani Awards, je tiens à vous adresser mes plus sincères remerciements.",
    "Par votre engagement, votre disponibilité et votre accompagnement sous de multiples formes, vous avez apporté une contribution précieuse à la réussite des Balani Awards, et tout particulièrement de cette 4ᵉ édition.",
    "Cette attestation de mérite est le témoignage de notre profonde reconnaissance. Votre soutien nous honore, et il nous engage à faire toujours mieux.",
    "Les Balani Awards forment le vœu de vous compter encore à leurs côtés lors des prochaines éditions.",
]

def paras_merite(accord=""):
    return [p.replace("vous êtes resté.", "vous êtes resté" + accord + ".") for p in MERITE_PARAS]

def page(salut, prenom, nom, photo, paras=MERITE_PARAS, tag="ATTESTATION DE MÉRITE",
         sous_titre="DE LA 1ʳᵉ À LA 4ᵉ ÉDITION", fonction="", salutation="",
         cloture="Avec toute ma gratitude et ma reconnaissance,"):
    ph = ''
    if photo:
        im = Image.open(ROOT / photo).convert('RGB'); im.thumbnail((1100, 1100))
        buf = io.BytesIO(); im.save(buf, 'JPEG', quality=84)
        ph = 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
    sig, cachet = ac.img_src('Signature'), ac.img_src("Cachet de l'Association Lonni")
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Merci {e(prenom)} — Balani Awards</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:radial-gradient(120% 70% at 50% 0%,#2a2112 0%,#0d0b08 60%) fixed,#0d0b08;color:#2e271c;font-family:Montserrat,system-ui,sans-serif;min-height:100vh}}
main{{max-width:600px;margin:0 auto;padding:30px 16px 40px}}
.brand{{text-align:center;font-weight:800;letter-spacing:.3em;font-size:15px;color:#d8b45a;margin-bottom:20px}}
.brand span{{display:block;font-weight:500;letter-spacing:.4em;font-size:11px;color:#b8ad98;margin-top:4px}}
.photo{{position:relative;border-radius:18px;overflow:hidden;border:1px solid rgba(216,180,90,.35);box-shadow:0 20px 50px rgba(0,0,0,.55)}}
.photo img{{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 15%}}

.fn{{text-align:center;font-size:12px;font-weight:600;letter-spacing:.14em;color:#6b5a3a;margin-top:4px;text-transform:uppercase}}
.nom{{text-align:center;font-weight:800;font-size:clamp(20px,5.5vw,26px);color:#8a6a26;margin-top:12px;letter-spacing:.02em}}
.letter{{background:linear-gradient(135deg,#fdf9ef,#f6eedb);border-radius:16px;border-top:6px solid #c9a24b;padding:26px 24px 26px;margin-top:18px;box-shadow:0 20px 50px rgba(0,0,0,.55)}}
.tag{{display:block;width:max-content;margin:0 auto;font-size:11px;font-weight:700;letter-spacing:.16em;color:#1a1408;background:linear-gradient(90deg,#d8b45a,#f0d98f);padding:7px 14px;border-radius:999px}}
h1{{font-family:"Cormorant Garamond",Georgia,serif;font-weight:600;font-size:clamp(28px,7vw,36px);color:#15120d;margin:20px 0 12px}}
p{{font-size:15.5px;line-height:1.75}} p+p{{margin-top:12px}}
.sign{{margin-top:20px;position:relative;height:120px}}
.sign img.s{{position:absolute;left:-10px;bottom:22px;width:230px}}
.sign img.c{{position:absolute;left:170px;bottom:0;width:115px;transform:rotate(-10deg);opacity:.95}}
.who{{border-top:1px solid #c9a24b;padding-top:8px;max-width:300px}}
.who b{{display:block;font-size:11px;letter-spacing:.22em;color:#8a6a26}}
.who span{{font-weight:600;font-size:14px;color:#15120d}}
footer{{text-align:center;color:#b8ad98;font-size:12px;margin-top:26px;letter-spacing:.08em}}
</style></head><body><main>
<div class="brand">BALANI AWARDS<span>{e(sous_titre)}</span></div>
{('<div class="photo"><img src="' + ph + '" alt="' + e(nom) + '"></div>') if ph else ''}
<section class="letter">
<span class="tag">{e(tag)}</span>
<div class="nom">{e(nom)}</div>{('<div class="fn">' + e(fonction) + '</div>') if fonction else ''}
<h1>{e(salutation or (salut + " " + prenom))},</h1>
{''.join('<p>' + e(x) + '</p>' for x in paras)}
<p>{e(cloture)}</p>
<div class="sign"><img class="s" src="{sig}" alt="Signature"><img class="c" src="{cachet}" alt="Cachet"></div>
<div class="who"><b>LE COMMISSAIRE GÉNÉRAL</b><span>Dr Abdoul Rasack TRAORÉ</span></div>
</section>
<footer>© Balani Awards 2026</footer>
</main></body></html>"""

if __name__ == '__main__':
    out = ROOT.parent / 'attestations_merite'
    ac.ROLE = ROLE
    ac.TEMPLATE = (ac.TEMPLATE.replace('DE RECONNAISSANCE', 'DE MÉRITE')
                   .replace('Attestation de reconnaissance', 'Attestation de mérite'))
    for item in MERITE:
        d = item if isinstance(item, dict) else dict(nom=item[0], photo=item[1])
        aff, salut, prenom = ac.parse(d['nom'])
        sal = d.get('salutation') or f"{salut} {prenom}"
        eng = d.get('style') == 'engagement'
        ac.ROLE = d.get('role', ROLE_ENGAGEMENT if eng else ROLE)
        slug = 'merite-' + ac.slugify(aff)
        paras = d.get('paras') or (PARAS_ENGAGEMENT if eng else paras_merite(d.get('accord', '')))
        (ROOT / f'{slug}.html').write_text(page(salut, prenom, aff, d['photo'], paras, fonction=d.get('fonction', ''),
                                                salutation=d.get('salutation', ''),
                                                sous_titre="4ᵉ ÉDITION · 2026" if eng else "DE LA 1ʳᵉ À LA 4ᵉ ÉDITION",
                                                **({'cloture': d['cloture']} if d.get('cloture') else {})),
                                           encoding='utf-8')
        if d.get('texte'):
            txt = d['texte']
        elif eng:
            txt = texte_engagement(sal)
        elif d.get('multiple'):
            txt = texte_multiple(sal)
        else:
            txt = texte(salut, prenom)
        print(ac.attestation(aff, ac.BASE + slug + '.html', 'Attestation_Merite_' + ac.slugify(aff).replace('-', '_'),
                             out, txt))
