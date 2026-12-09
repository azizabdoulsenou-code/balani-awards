"""Attestations de REMERCIEMENT (partenaires / soutiens de la 4e édition) + page avec photo et message.

Usage : python3 attestation_remerciement.py   (la liste est dans REMERCIEMENTS ci-dessous)
Photo : merci-partenaire-<slug>.jpg ; page : merci-partenaire-<slug>.html (non listée sur l'accueil).
"""
from pathlib import Path
import attestation_comite as ac
import attestation_merite as am

ROOT = Path(__file__).resolve().parent
REMERCIEMENTS = [  # (civilité + nom, fonction, photo)
    ("Mme Iklass PARÉ", "PDG d'Iklass Communication", "merci-partenaire-iklass-pare.jpg"),
]

def texte(salut, prenom):
    return (f"{salut} {prenom}, par votre accompagnement attentionné et votre soutien précieux, vous avez "
            "contribué de manière décisive à la réussite de cette 4ᵉ édition des Balani Awards. Votre confiance "
            "nous honore : recevez ma plus sincère et profonde gratitude.")

PARAS = [
    "Certaines rencontres changent le cours d'une aventure. La vôtre en fait partie.",
    "Tout au long de la préparation de cette 4ᵉ édition des Balani Awards, vous avez été à nos côtés. Avec Iklass Communication, vous nous avez accompagnés avec professionnalisme, générosité et une rare bienveillance.",
    "Votre soutien a été bien plus qu'une aide : c'était un acte de confiance. Vous avez cru en notre vision et vous l'avez aidée à briller. Une part de la lumière de cette édition vous revient.",
    "Au nom de toute l'équipe des Balani Awards, je vous dis merci, du fond du cœur.",
]

if __name__ == '__main__':
    out = ROOT.parent / 'attestations_remerciement'
    ac.TEMPLATE = (ac.TEMPLATE.replace('DE RECONNAISSANCE', 'DE REMERCIEMENT')
                   .replace('Attestation de reconnaissance', 'Attestation de remerciement'))
    for n, fonction, photo in REMERCIEMENTS:
        aff, salut, prenom = ac.parse(n)
        ac.ROLE = fonction.upper()
        slug = 'merci-partenaire-' + ac.slugify(aff)
        (ROOT / f'{slug}.html').write_text(am.page(salut, prenom, aff, photo, PARAS, "ATTESTATION DE REMERCIEMENT",
                                                   "4ᵉ ÉDITION · 2026", fonction), encoding='utf-8')
        print(ac.attestation(aff, ac.BASE + slug + '.html', 'Attestation_Remerciement_' + ac.slugify(aff).replace('-', '_'),
                             out, texte(salut, prenom)))
