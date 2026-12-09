"""Attestations de REMERCIEMENT (partenaires / mécènes de la 4e édition) + page avec photo et message.

Usage : python3 attestation_remerciement.py            -> tous
        python3 attestation_remerciement.py <slug>     -> un seul (ex. ibrahim-ouedraogo)
Photo (facultative) : merci-partenaire-<...>.jpg ; page : merci-partenaire-<slug>.html (non listée sur l'accueil).
Ton voulu par l'utilisateur : formel, « Camarade » + titre (pas « Madame/Monsieur »).
"""
import sys
from pathlib import Path
import attestation_comite as ac
import attestation_merite as am

ROOT = Path(__file__).resolve().parent
CLOTURE_TPL = "Veuillez agréer, {}, l'expression de ma haute considération et de ma profonde gratitude."

REMERCIEMENTS = [
    dict(nom="Mme Iklass Firdaous Faizatou PARÉ", fonction="PDG IKLASS COMMUNICATION",
         photo="merci-partenaire-iklass-pare.jpg",
         salutation="Camarade PDG IKLASS COMMUNICATION",
         texte=("Camarade PDG IKLASS COMMUNICATION, par l'accompagnement constant et le soutien précieux que vous "
                "avez apportés aux Balani Awards, vous avez contribué de manière décisive à la réussite de cette "
                "4ᵉ édition. Veuillez recevoir l'expression de ma profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, ainsi qu'à Iklass Communication, mes plus sincères remerciements.",
             "Tout au long de la préparation de cette 4ᵉ édition, en votre qualité de PDG IKLASS COMMUNICATION, vous avez accompagné notre organisation avec un professionnalisme, une générosité et une constance remarquables.",
             "Votre soutien a été bien plus qu'une contribution : il a été un véritable gage de confiance. En croyant en notre vision, vous lui avez permis de prendre toute sa dimension, et une part de la réussite de cette édition vous revient.",
             "Les Balani Awards sont honorés de compter Iklass Communication parmi leurs partenaires, et formulent le vœu que cette collaboration se poursuive et se renforce lors des prochaines éditions.",
         ],
         cloture=CLOTURE_TPL.format("Camarade PDG")),
    dict(nom="M. Ibrahim OUEDRAOGO", fonction="OPÉRATEUR ÉCONOMIQUE · MÉCÈNE DES BALANI AWARDS",
         photo=None,
         salutation="Camarade Ibrahim OUEDRAOGO",
         texte=("Camarade Ibrahim OUEDRAOGO, par votre précieux soutien et votre générosité envers la culture, vous "
                "avez accompagné les Balani Awards tout au long de cette année et contribué à la réussite de cette "
                "4ᵉ édition. Veuillez recevoir l'expression de ma profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser mes plus sincères remerciements.",
             "Opérateur économique et grand mécène de la culture, vous soutenez avec constance les initiatives qui font vivre et rayonner nos talents. Cette année, vous avez choisi d'accompagner les Balani Awards, et votre soutien a été déterminant pour la réussite de cette 4ᵉ édition.",
             "Votre générosité n'est pas seulement un appui : c'est un acte de foi en la culture et en celles et ceux qui la portent. Elle nous honore, et elle nous engage à faire toujours mieux.",
             "Les Balani Awards sont fiers de vous compter parmi leurs soutiens, et formulent le vœu que ce compagnonnage se poursuive lors des prochaines éditions.",
         ],
         cloture=CLOTURE_TPL.format("Camarade")),
    dict(nom="M. Daouda OUEDRAOGO", fonction="PDG VERITAS GROUP INTERNATIONAL",
         photo="merci-partenaire-daouda-ouedraogo.jpg",
         salutation="Camarade PDG VERITAS GROUP INTERNATIONAL",
         texte=("Camarade PDG VERITAS GROUP INTERNATIONAL, par votre accompagnement inestimable et votre soutien "
                "constant, vous avez contribué de manière décisive à la réussite de cette 4ᵉ édition des Balani "
                "Awards. Veuillez recevoir l'expression de ma profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, ainsi qu'à Veritas Group International, mes plus sincères remerciements.",
             "Tout au long de cette 4ᵉ édition, en votre qualité de PDG VERITAS GROUP INTERNATIONAL, vous nous avez apporté un accompagnement inestimable, avec une générosité et une constance qui nous ont profondément touchés.",
             "Votre soutien a été bien plus qu'une contribution : il a été un véritable gage de confiance. En croyant en notre vision, vous lui avez permis de prendre toute sa dimension, et une part de la réussite de cette édition vous revient.",
             "Les Balani Awards sont honorés de compter Veritas Group International parmi leurs partenaires, et formulent le vœu que cette collaboration se poursuive et se renforce lors des prochaines éditions.",
         ],
         cloture=CLOTURE_TPL.format("Camarade PDG")),
]

if __name__ == '__main__':
    out = ROOT.parent / 'attestations_remerciement'
    ac.TEMPLATE = (ac.TEMPLATE.replace('DE RECONNAISSANCE', 'DE REMERCIEMENT')
                   .replace('Attestation de reconnaissance', 'Attestation de remerciement'))
    seuls = sys.argv[1:]
    for r in REMERCIEMENTS:
        aff, salut, prenom = ac.parse(r['nom'])
        s = ac.slugify(aff)
        if seuls and s not in seuls:
            continue
        ac.ROLE = r['fonction']
        slug = 'merci-partenaire-' + s
        (ROOT / f'{slug}.html').write_text(am.page(salut, prenom, aff, r['photo'], r['paras'], "ATTESTATION DE REMERCIEMENT",
                                                   "4ᵉ ÉDITION · 2026", r['fonction'], r['salutation'], r['cloture']),
                                           encoding='utf-8')
        print(ac.attestation(aff, ac.BASE + slug + '.html', 'Attestation_Remerciement_' + s.replace('-', '_'), out, r['texte']))
