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
    dict(nom="M. Siaka COULIBALY",
         fonction="Conseiller Technique du Gouverneur de la région du Guiriko · Entrepreneur culturel · Promoteur du festival Allons à Bobo",
         role="CONSEILLER TECHNIQUE DU GOUVERNEUR DE LA RÉGION DU GUIRIKO<br>ENTREPRENEUR CULTUREL · PROMOTEUR DU FESTIVAL ALLONS À BOBO",
         photo=None,
         salutation="Camarade Conseiller Technique",
         texte=("Camarade Conseiller Technique, par votre engagement en faveur de la culture et votre précieux "
                "accompagnement, vous avez contribué à la réussite de cette 4ᵉ édition des Balani Awards. "
                "Veuillez recevoir l'expression de ma profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser mes plus sincères remerciements.",
             "Entrepreneur culturel, Conseiller Technique du Gouverneur de la région du Guiriko et promoteur du festival de musique « Allons à Bobo », vous êtes un acteur engagé de la vie culturelle de notre région.",
             "Votre accompagnement de cette 4ᵉ édition a été un soutien précieux. En croyant en notre vision, vous avez contribué à faire rayonner les talents du Guiriko et à donner aux Balani Awards toute leur dimension.",
             "Les Balani Awards vous en sont profondément reconnaissants, et formulent le vœu que cette collaboration se poursuive lors des prochaines éditions.",
         ],
         cloture=CLOTURE_TPL.format("Camarade Conseiller Technique")),
    dict(nom="M. Boukary MALGOUBRI",
         fonction="Directeur Régional de la Communication, de la Culture, des Arts et du Tourisme du Guiriko",
         role="DIRECTEUR RÉGIONAL DE LA COMMUNICATION, DE LA CULTURE,<br>DES ARTS ET DU TOURISME DU GUIRIKO",
         photo=None,
         salutation="Camarade Directeur Régional",
         texte=("Camarade Directeur Régional, par votre accompagnement institutionnel et votre soutien constant à "
                "la culture, vous avez contribué de manière décisive à la réussite de cette 4ᵉ édition des Balani "
                "Awards. Veuillez recevoir l'expression de ma profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser mes plus sincères remerciements.",
             "En votre qualité de Directeur Régional de la Communication, de la Culture, des Arts et du Tourisme du Guiriko, vous avez apporté aux Balani Awards un accompagnement attentif et un soutien institutionnel précieux.",
             "Votre engagement en faveur de la culture et des artistes de notre région a largement contribué à la réussite de cette 4ᵉ édition. Une part de ce succès vous revient.",
             "Les Balani Awards vous en sont profondément reconnaissants, et formulent le vœu que cette collaboration se poursuive et se renforce lors des prochaines éditions.",
         ],
         cloture=CLOTURE_TPL.format("Camarade Directeur Régional")),
    dict(nom="M. Sonde Issa TRAORE", fonction="PDG SIT ÉLECTRIQUE",
         photo=None,
         salutation="Camarade PDG SIT ÉLECTRIQUE",
         texte=("Camarade PDG SIT ÉLECTRIQUE, par votre précieux soutien et votre accompagnement généreux, vous "
                "avez contribué de manière décisive à la réussite de cette 4ᵉ édition des Balani Awards. Veuillez "
                "recevoir l'expression de ma profonde gratitude."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, ainsi qu'à SIT ÉLECTRIQUE, mes plus sincères remerciements.",
             "À la tête de SIT ÉLECTRIQUE, entreprise spécialisée dans la vente d'appareils électroniques, de téléphones portables et d'accessoires à Bobo-Dioulasso, vous contribuez chaque jour au dynamisme économique de notre ville.",
             "En choisissant d'accompagner cette 4ᵉ édition, vous avez montré que l'entreprise et la culture peuvent avancer main dans la main. Votre soutien a été un véritable gage de confiance, et une part de la réussite de cette édition vous revient.",
             "Les Balani Awards sont honorés de compter SIT ÉLECTRIQUE parmi leurs partenaires, et formulent le vœu que cette collaboration se poursuive et se renforce lors des prochaines éditions.",
         ],
         cloture=CLOTURE_TPL.format("Camarade PDG")),
    dict(nom="Commandant WATTAO", titre="RECONNAISSANCE",
         fonction="Chef d'escadron de la FORSATEC Hôrônya", role="CHEF D'ESCADRON DE LA FORSATEC HÔRÔNYA",
         photo=None,
         salutation="Mon Commandant",
         texte=("Mon Commandant, pour votre engagement sans faille et le remarquable travail de sécurisation "
                "accompli avec vos hommes sur l'ensemble du territoire national, au service de la paix et de la "
                "quiétude des populations, recevez l'expression de ma profonde gratitude et de mon plus grand respect."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, avec tout le respect qui sied à votre rang et à votre mission, l'expression de notre profonde gratitude.",
             "En votre qualité de Chef d'escadron de la FORSATEC Hôrônya, vous conduisez avec vos hommes un travail de sécurisation remarquable sur l'ensemble du territoire national. Par votre courage, votre abnégation et votre sens du devoir, vous contribuez chaque jour à préserver la paix et la quiétude des populations.",
             "C'est grâce à cet engagement de tous les instants que des événements comme les Balani Awards peuvent se tenir dans la sérénité, et que la culture peut continuer de rassembler et de faire rayonner notre pays.",
             "Les Balani Awards vous rendent un hommage respectueux, ainsi qu'à l'ensemble des hommes et des femmes engagés à vos côtés pour la sécurité de notre patrie.",
         ],
         cloture="Veuillez agréer, mon Commandant, l'expression de ma très haute considération et de mon profond respect."),
    dict(nom="M. Omar TRAORÉ", titre="RECONNAISSANCE",
         fonction="Chargé de Mission à la Présidence du Faso", role="CHARGÉ DE MISSION À LA PRÉSIDENCE DU FASO",
         photo=None,
         salutation="Camarade Chargé de Mission",
         texte=("Camarade Chargé de Mission, pour votre engagement constant en faveur du développement de la région "
                "du Guiriko et pour votre action déterminante au service du rayonnement du Kénédougou, recevez "
                "l'expression de ma profonde gratitude et de mon plus grand respect."),
         paras=[
             "Au nom du Commissariat Général des Balani Awards, j'ai l'honneur de vous adresser, avec tout le respect qui sied à votre rang et à vos hautes fonctions, l'expression de notre profonde gratitude.",
             "En votre qualité de Chargé de Mission à la Présidence du Faso, vous vous investissez avec constance pour le développement de la région du Guiriko en général, et pour le rayonnement de la province du Kénédougou en particulier.",
             "Votre engagement au service du développement de notre région est une source d'inspiration. Il contribue à créer les conditions dans lesquelles des initiatives comme les Balani Awards peuvent grandir et rayonner.",
             "Les Balani Awards vous rendent un hommage respectueux, et forment le vœu de vous compter encore à leurs côtés lors des prochaines éditions.",
         ],
         cloture="Veuillez agréer, Camarade Chargé de Mission, l'expression de ma très haute considération et de mon profond respect."),
]

if __name__ == '__main__':
    out = ROOT.parent / 'attestations_remerciement'
    BASE_TEMPLATE = ac.TEMPLATE
    seuls = sys.argv[1:]
    for r in REMERCIEMENTS:
        aff, salut, prenom = ac.parse(r['nom'])
        s = ac.slugify(aff)
        if seuls and s not in seuls:
            continue
        ac.ROLE = r.get('role', r['fonction'])
        titre = r.get('titre', 'REMERCIEMENT')
        ac.TEMPLATE = (BASE_TEMPLATE.replace('DE RECONNAISSANCE', 'DE ' + titre)
                       .replace('Attestation de reconnaissance', 'Attestation de ' + titre.lower()))
        slug = 'merci-partenaire-' + s
        (ROOT / f'{slug}.html').write_text(am.page(salut, prenom, aff, r['photo'], r['paras'], "ATTESTATION DE " + r.get('titre', 'REMERCIEMENT'),
                                                   "4ᵉ ÉDITION · 2026", r['fonction'], r['salutation'], r['cloture']),
                                           encoding='utf-8')
        print(ac.attestation(aff, ac.BASE + slug + '.html', 'Attestation_' + r.get('titre', 'REMERCIEMENT').capitalize() + '_' + s.replace('-', '_'), out, r['texte']))
