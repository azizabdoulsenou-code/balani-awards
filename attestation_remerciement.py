"""Attestations de REMERCIEMENT (partenaires / soutiens de la 4e édition) + page avec photo et message.

Usage : python3 attestation_remerciement.py   (la liste est dans REMERCIEMENTS ci-dessous)
Photo : merci-partenaire-<slug>.jpg ; page : merci-partenaire-<slug>.html (non listée sur l'accueil).
"""
from pathlib import Path
import attestation_comite as ac
import attestation_merite as am

ROOT = Path(__file__).resolve().parent
REMERCIEMENTS = [  # (civilité + nom, fonction, photo)
    ("Mme Iklass Firdaous Faizatou PARÉ", "PDG IKLASS COMMUNICATION", "merci-partenaire-iklass-pare.jpg"),
]

SALUTATION = "Camarade PDG IKLASS COMMUNICATION"

def texte(salut, prenom):
    return ("Camarade PDG IKLASS COMMUNICATION, par l'accompagnement constant et le soutien précieux que vous "
            "avez apportés aux Balani Awards, vous avez contribué de manière décisive à la réussite de cette "
            "4ᵉ édition. Veuillez recevoir l'expression de ma profonde gratitude.")

PARAS = [
    "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, ainsi qu'à Iklass Communication, mes plus sincères remerciements.",
    "Tout au long de la préparation de cette 4ᵉ édition, en votre qualité de PDG IKLASS COMMUNICATION, vous avez accompagné notre organisation avec un professionnalisme, une générosité et une constance remarquables.",
    "Votre soutien a été bien plus qu'une contribution : il a été un véritable gage de confiance. En croyant en notre vision, vous lui avez permis de prendre toute sa dimension, et une part de la réussite de cette édition vous revient.",
    "Les Balani Awards sont honorés de compter Iklass Communication parmi leurs partenaires, et formulent le vœu que cette collaboration se poursuive et se renforce lors des prochaines éditions.",
]
CLOTURE = "Veuillez agréer, Camarade PDG, l'expression de ma haute considération et de ma profonde gratitude."

if __name__ == '__main__':
    out = ROOT.parent / 'attestations_remerciement'
    ac.TEMPLATE = (ac.TEMPLATE.replace('DE RECONNAISSANCE', 'DE REMERCIEMENT')
                   .replace('Attestation de reconnaissance', 'Attestation de remerciement'))
    for n, fonction, photo in REMERCIEMENTS:
        aff, salut, prenom = ac.parse(n)
        ac.ROLE = fonction.upper()
        slug = 'merci-partenaire-' + ac.slugify(aff)
        (ROOT / f'{slug}.html').write_text(am.page(salut, prenom, aff, photo, PARAS, "ATTESTATION DE REMERCIEMENT",
                                                   "4ᵉ ÉDITION · 2026", fonction, SALUTATION, CLOTURE), encoding='utf-8')
        print(ac.attestation(aff, ac.BASE + slug + '.html', 'Attestation_Remerciement_' + ac.slugify(aff).replace('-', '_'),
                             out, texte(salut, prenom)))
