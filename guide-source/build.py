# -*- coding: utf-8 -*-
"""Génère guide-airbnb-paris-2026.html (OPTIMI, édition décembre 2026)."""
import html as H

OUT = "/Users/agencedes3pics/Desktop/optimi-site/guide-source/guide-airbnb-paris-2026.html"
FOOT = "Guide Airbnb Paris 2026 · OPTIMI · Édition décembre 2026"
NB = " "  # espace fine insécable

# ---------- helpers ----------
def box(kind, title, body):
    return f'<div class="box {kind}"><div class="box-t">{title}</div>{body}</div>'

def tip(body, title="Conseil"):
    return box("tip", title, body)

def warn(body, title="Point de vigilance"):
    return box("warn", title, body)

def ex(body, title="Exemple indicatif, non contractuel"):
    return box("ex", title, body)

def optimi(body, title="Ce que fait OPTIMI"):
    return box("opt", title, body)

def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def table(head, rows, cls=""):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in row) + "</tr>" for row in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def checklist(groups):
    out = ""
    for title, items in groups:
        out += f'<div class="ck"><h3>{title}</h3><ul class="checks">' + "".join(
            f"<li><span class=\"sq\"></span>{i}</li>" for i in items) + "</ul></div>"
    return out

def calc(rows, total=None):
    r = "".join(f'<tr><td>{a}</td><td class="num">{b}</td></tr>' for a, b in rows)
    if total:
        r += f'<tr class="tot"><td>{total[0]}</td><td class="num">{total[1]}</td></tr>'
    return f'<table class="calc"><tbody>{r}</tbody></table>'

# ---------- pages ----------
pages = []  # dict(kind, toc, section, html)

def page(toc, section, body, kind="std", title=None):
    pages.append(dict(kind=kind, toc=toc, section=section, body=body, title=title or toc))

def divider(num, name, tagline, intro, items):
    pages.append(dict(kind="div", toc=None, section=f"Profil {num}", num=num, name=name,
                      tagline=tagline, intro=intro, items=items, title=name))

# ===== INTRODUCTION =====
S0 = "Introduction"

page("Paris en 2026 : ce qui a changé", S0, f"""
<p class="lead">Paris reste l'un des marchés de location courte durée les plus demandés d'Europe. Mais les règles se sont nettement durcies depuis la loi Le Meur du 19 novembre 2024. En 2026, louer sur Airbnb à Paris demande plus de méthode qu'il y a cinq ans.</p>
<h3>Une demande soutenue toute l'année</h3>
<p>La demande parisienne repose sur plusieurs moteurs qui se relaient au fil des saisons :</p>
{ul([
 "<strong>le tourisme de loisirs</strong>, français, européen et international, avec des pointes au printemps, en été et pendant les fêtes de fin d'année ;",
 "<strong>les voyages d'affaires</strong>, portés par les sièges des grands groupes et les salons professionnels (Porte de Versailles, Paris Nord Villepinte) ;",
 "<strong>les grands événements</strong> : Fashion Weeks, Roland-Garros, concerts, compétitions sportives, qui font nettement monter les prix à la nuitée ;",
 "<strong>la mobilité</strong> : étudiants, stagiaires, salariés en mission, qui cherchent des logements meublés pour quelques mois."])}
<h3>Ce qui a changé pour les propriétaires</h3>
{table(["Sujet", "La règle en vigueur au 2 décembre 2026"], [
 ["Résidence principale", "90 jours de location par an à Paris depuis le 1<sup>er</sup> janvier 2025 (plafond national de 120 jours, que les communes peuvent abaisser à 90)."],
 ["Enregistrement", "Obligatoire là où la commune l'a instauré, comme Paris. Téléservice national « Mon meublé de tourisme » annoncé pour le 1<sup>er</sup> trimestre 2027."],
 ["Fiscalité", f"Micro-BIC des meublés de tourisme non classés : abattement de 30{NB}% dans la limite de 15{NB}000{NB}€ de recettes (depuis les revenus 2025)."],
 ["Plus-value", "Réintégration des amortissements déduits dans la plus-value imposable à la revente (loi de finances 2025)."],
 ["Copropriété", "Interdiction possible des meublés de tourisme à la majorité des deux tiers, dans certaines copropriétés."],
 ["Résidence secondaire", "À Paris, location courte durée soumise à autorisation de changement d'usage et, en principe, à compensation."],
])}
{tip("<p>Ces changements ne ferment pas la porte à la location courte durée. Ils favorisent les propriétaires qui connaissent les règles, choisissent le bon cadre pour leur bien (courte durée, bail mobilité, meublé classique) et pilotent leurs prix avec soin.</p>", "À retenir")}
""")

page("Pourquoi ce guide, et comment l'utiliser", S0, f"""
<p class="lead">Ce guide a été rédigé par l'équipe OPTIMI, qui gère plus de 40 logements à Paris et en Île-de-France et accompagne plus de 200 hôtes en location courte durée. Il rassemble ce que nous expliquons chaque semaine aux propriétaires que nous rencontrons.</p>
<h3>Une approche par profil</h3>
<p>Un propriétaire qui loue sa résidence principale pendant ses vacances, un investisseur qui achète un studio et un propriétaire de plusieurs biens n'ont ni les mêmes règles, ni la même fiscalité, ni les mêmes leviers. Le guide est donc découpé en trois parties autonomes : allez directement à celle qui vous concerne.</p>
<h3>Une information datée et vérifiable</h3>
<p>Les règles citées sont à jour au 2 décembre 2026. Les seuils fiscaux ont été vérifiés sur service-public.gouv.fr et impots.gouv.fr. La réglementation évolue souvent : vérifiez toujours la règle applicable à votre commune et à votre situation, et faites valider vos choix fiscaux par un expert-comptable.</p>
<h3>Les encadrés à repérer</h3>
<div class="legend">
 {tip("<p>Une recommandation pratique, issue de notre expérience de gestion.</p>")}
 {warn("<p>Une erreur fréquente, une sanction ou une règle souvent mal comprise.</p>")}
 {ex("<p>Un calcul illustratif. Les hypothèses sont indiquées ; les chiffres ne sont ni une promesse ni une prévision pour votre bien.</p>")}
 {optimi("<p>Ce que notre équipe prend en charge lorsque vous nous confiez votre bien.</p>")}
</div>
<h3>Ce que ce guide n'est pas</h3>
<p>Ce n'est pas un conseil juridique ou fiscal personnalisé. Pour une décision engageante (achat, choix du régime fiscal, création de société), faites-vous accompagner par un professionnel : expert-comptable, notaire ou avocat.</p>
""")

page("Les 3 profils de propriétaires", S0, f"""
<p class="lead">Identifiez votre profil : c'est lui qui détermine les règles qui s'appliquent à votre bien.</p>
<div class="profiles">
 <div class="prof"><div class="prof-n">Profil 1</div><h3>Propriétaire occupant</h3>
 <p>Vous habitez le logement au moins 8 mois par an et vous le louez pendant vos absences : vacances, déplacements, séjours à l'étranger.</p>
 {ul(["90 jours de location par an au maximum à Paris", "Numéro d'enregistrement obligatoire", "Micro-BIC ou régime réel", "Objectif : un complément de revenus"])}
 <div class="prof-p">Pages {{P1}}</div></div>
 <div class="prof"><div class="prof-n">Profil 2</div><h3>Investisseur locatif</h3>
 <p>Vous possédez un logement qui n'est pas votre résidence principale, ou vous envisagez d'en acheter un pour le louer.</p>
 {ul(["À Paris : changement d'usage et compensation pour la courte durée", "Bail mobilité et meublé classique comme alternatives", "Statut LMNP, régime réel et amortissements", "Objectif : la rentabilité dans un cadre légal"])}
 <div class="prof-p">Pages {{P2}}</div></div>
 <div class="prof"><div class="prof-n">Profil 3</div><h3>Multi-biens</h3>
 <p>Vous possédez plusieurs logements meublés, ou vous développez un patrimoine locatif sur plusieurs années.</p>
 {ul(["Seuils du statut LMP", "Structuration juridique", "Gestion centralisée", "Objectif : piloter un portefeuille"])}
 <div class="prof-p">Pages {{P3}}</div></div>
</div>
<h3>La question à vous poser d'abord</h3>
{table(["Votre situation", "Ce qui s'applique à Paris", "Profil"], [
 ["J'habite le logement au moins 8 mois par an", "Location courte durée possible 90 jours par an, avec numéro d'enregistrement", "1"],
 ["Le logement n'est pas ma résidence principale", "Courte durée seulement avec autorisation de changement d'usage (et en principe compensation) ; sinon bail mobilité ou meublé classique", "2"],
 ["Je possède plusieurs logements meublés", "Les mêmes règles, bien par bien, plus les questions de statut fiscal et de structure", "3"],
])}
{warn("<p>Le statut d'un logement peut changer. Si vous déménagez en gardant votre ancien appartement, il devient une résidence secondaire : la règle des 90 jours ne s'applique plus, et sa location courte durée exige à Paris une autorisation de changement d'usage. Revoyez votre situation à chaque changement de vie.</p>", "Votre situation évolue")}
""")

# ===== PROFIL 1 =====
divider(1, "Propriétaire occupant", "Louer votre résidence principale pendant vos absences",
        "Vous habitez votre logement et vous souhaitez le louer quand vous n'y êtes pas. C'est le cas le plus simple à Paris, à condition de respecter le plafond de jours et de déclarer votre meublé.",
        None)

S1 = "Profil 1 · Propriétaire occupant"

page("La règle des 90 jours à Paris", S1, f"""
<p class="lead">La location en meublé de tourisme d'une résidence principale est soumise à un plafond national de 120 jours par an, que les communes peuvent abaisser à 90. C'est le cas de Paris depuis le 1<sup>er</sup> janvier 2025. Ailleurs, la règle est à vérifier commune par commune.</p>
<h3>Qu'est-ce qu'une résidence principale ?</h3>
<p>C'est le logement que vous occupez au moins 8 mois par an, sauf obligation professionnelle, raison de santé ou cas de force majeure. Si vous l'occupez moins, ce n'est plus une résidence principale : sa location courte durée relève alors du changement d'usage (voir le profil 2).</p>
<h3>Comment compter les 90 jours</h3>
{ul([
 "Le décompte se fait par année civile, du 1<sup>er</sup> janvier au 31 décembre.",
 "Les nuits louées sur toutes les plateformes s'additionnent : 50 nuits sur Airbnb et 50 nuits sur Booking.com font 100 nuits.",
 "Certaines plateformes bloquent le calendrier une fois le plafond atteint, mais le décompte reste de votre responsabilité.",
 "Louer une chambre de votre logement pendant que vous y habitez n'est pas la même situation que louer le logement entier : renseignez-vous sur les règles propres à ce cas."])}
<h3>Les sanctions</h3>
{table(["Manquement", "Sanction maximale"], [
 ["Dépassement du plafond de jours (résidence principale)", f"Amende civile jusqu'à 15{NB}000{NB}€ (loi Le Meur)"],
 ["Défaut d'enregistrement", f"Amende jusqu'à 10{NB}000{NB}€"],
 ["Fausse déclaration ou faux numéro d'enregistrement", f"Amende jusqu'à 20{NB}000{NB}€"],
 ["Location courte durée d'un logement qui n'est pas une résidence principale, sans autorisation de changement d'usage", f"Amende civile jusqu'à 100{NB}000{NB}€ par logement (loi Le Meur)"],
])}
{warn("<p>Déclarer comme résidence principale un logement que vous n'occupez pas 8 mois par an expose aux sanctions du changement d'usage illicite. La Ville de Paris contrôle activement, notamment en croisant ses données avec celles transmises par les plateformes.</p>")}
{optimi("<p>Nous suivons le nombre de nuits louées sur chaque plateforme et nous ajustons le calendrier pour rester sous le plafond.</p>")}
""")

page("Déclaration et numéro d'enregistrement", S1, f"""
<p class="lead">À Paris, tout meublé de tourisme, y compris une résidence principale, doit être déclaré auprès de la Ville et recevoir un numéro d'enregistrement, à afficher sur chaque annonce.</p>
<h3>Où en est l'enregistrement en 2026 ?</h3>
<p>La loi Le Meur généralise la déclaration avec enregistrement des meublés de tourisme, via un téléservice national. La loi prévoyait cette généralisation au plus tard le 20 mai 2026 ; la mise en service du téléservice national, baptisé « Mon meublé de tourisme », a été reportée au 1<sup>er</sup> trimestre 2027 (date exacte non annoncée). Une fois le service ouvert, tous les loueurs, y compris ceux qui ont déjà un numéro délivré par leur commune, auront six mois pour s'y déclarer. D'ici là, l'enregistrement reste obligatoire dans les communes qui l'ont instauré, comme Paris.</p>
<h3>Les étapes à Paris</h3>
{ol([
 "Faites la déclaration en ligne sur le téléservice de la Ville de Paris (teleservices.paris.fr), ou sur le téléservice national dès sa mise en service, selon la procédure en vigueur à la date de votre démarche.",
 "Indiquez le statut du logement : résidence principale ou non.",
 "Recevez votre numéro d'enregistrement.",
 "Reportez ce numéro sur toutes vos annonces : Airbnb, Booking.com et toute autre plateforme."])}
<h3>Les informations demandées</h3>
{ul(["Votre identité et vos coordonnées", "L'adresse exacte du logement", "Le statut du logement (résidence principale ou non)", "Le nombre de pièces et la capacité d'accueil", "Le classement éventuel en meublé de tourisme (Atout France)"])}
<h3>Les autres obligations à ne pas oublier</h3>
{ul([
 "<strong>Taxe de séjour</strong> : elle est due par les voyageurs. Les grandes plateformes la collectent et la reversent pour les réservations faites chez elles ; vérifiez-le pour chaque canal, et collectez-la vous-même pour une réservation directe.",
 "<strong>Copropriété</strong> : le copropriétaire qui déclare un meublé de tourisme doit en informer le syndic.",
 "<strong>Assurance</strong> : prévenez votre assureur habitation (voir page {PG_ASSUR})."])}
{warn("<p>Une annonce sans numéro d'enregistrement peut être retirée par la plateforme, et le propriétaire s'expose à une amende. Faites la démarche avant la mise en ligne, pas après.</p>")}
""")

page("Fiscalité du propriétaire occupant", S1, f"""
<p class="lead">Les revenus d'une location meublée, même occasionnelle, relèvent des bénéfices industriels et commerciaux (BIC). Vous êtes loueur en meublé non professionnel (LMNP) dans la grande majorité des cas.</p>
<h3>Le micro-BIC depuis les revenus 2025</h3>
{table(["Type de location", "Abattement forfaitaire", "Plafond de recettes"], [
 ["Meublé de tourisme non classé", f"30{NB}%", f"15{NB}000{NB}€"],
 ["Meublé de tourisme classé (Atout France)", f"50{NB}%", f"77{NB}700{NB}€ (revenus 2025), 83{NB}600{NB}€ (revenus 2026)"],
])}
<p>Au-delà du plafond, le régime réel s'applique ; en dessous, vous pouvez y opter s'il est plus avantageux. Vous déduisez alors vos charges réelles au lieu de l'abattement. Les recettes se déclarent sur la déclaration complémentaire de revenus (formulaire 2042-C-PRO).</p>
{ex(calc([
 ("Recettes locatives annuelles", f"11{NB}250{NB}€"),
 (f"Abattement micro-BIC de 30{NB}% (meublé non classé)", f"− 3{NB}375{NB}€"),
 ("Base imposable", f"7{NB}875{NB}€"),
 (f"Impôt sur le revenu, hypothèse de tranche marginale à 30{NB}%", f"2{NB}363{NB}€"),
 (f"Prélèvements sociaux, hypothèse de 18,6{NB}%", f"1{NB}465{NB}€"),
], (f"Impôt et prélèvements estimés", f"3{NB}828{NB}€")) +
 f"<p class='small'>Hypothèses : meublé de tourisme non classé, recettes inférieures à 15{NB}000{NB}€. Taux de prélèvements sociaux de 18,6{NB}% : cas général des revenus du patrimoine selon service-public.gouv.fr (fiche F2329, consultée le 2 décembre 2026), à confirmer pour votre situation.</p>")}
<h3>Prélèvements sociaux et cotisations sociales</h3>
<p>Tant que vos recettes de location meublée ne dépassent pas 23{NB}000{NB}€ par an, l'activité relève de la gestion de votre patrimoine privé : vous payez des prélèvements sociaux, pas de cotisations sociales. Au-delà de 23{NB}000{NB}€ de recettes, un loueur de meublé de tourisme doit verser des cotisations sociales : au choix, régime micro-entrepreneur, travailleur indépendant ou régime général de la sécurité sociale, puis régime des indépendants au-delà du plafond micro. Source : service-public.gouv.fr, fiche F34102.</p>
{tip("<p>Le classement en meublé de tourisme (Atout France) fait passer l'abattement de 30 à 50 %. La démarche a un coût et des exigences d'équipement : comparez avec votre expert-comptable avant de vous lancer.</p>")}
""")

page("Tirer le meilleur de vos 90 nuits", S1, f"""
<p class="lead">Avec 90 nuits au maximum, l'enjeu n'est pas de louer le plus souvent possible, mais de louer aux meilleures dates et au bon prix.</p>
<h3>Les périodes les plus demandées à Paris</h3>
{table(["Période", "Pourquoi la demande monte", "À faire"], [
 ["Fashion Weeks (janvier, février-mars, juin, septembre-octobre)", "Afflux de professionnels de la mode et de la presse", "Ouvrir le calendrier tôt, prix plancher élevé"],
 ["Roland-Garros (fin mai - début juin)", "Visiteurs français et internationaux", "Séjours de plusieurs nuits, réservation anticipée"],
 ["Grands salons professionnels", "Clientèle d'affaires en semaine", "Surveiller le calendrier des salons"],
 ["Ponts de mai, vacances scolaires", "Tourisme français et européen", "Durée minimale de séjour adaptée"],
 ["Fêtes de fin d'année", "Tourisme de loisirs et familles", "Anticiper, la demande se forme tôt"],
])}
<p class="small">Les dates exactes changent chaque année : consultez les calendriers officiels des événements avant de fixer vos prix.</p>
<h3>Choisir les bonnes dates d'absence</h3>
<p>Si vous avez de la souplesse sur vos propres vacances, faites coïncider vos absences avec les semaines les plus demandées. Une semaine pendant un grand événement peut rapporter davantage que plusieurs semaines creuses, pour le même nombre de nuits décomptées.</p>
<h3>La durée minimale de séjour</h3>
{ul(["En période forte : imposez un minimum de 3 ou 4 nuits pour éviter les trous d'une nuit dans le calendrier.",
     "Chaque séjour entraîne un ménage et une remise de clés : moins de rotations, c'est moins de frais et d'usure.",
     "En période creuse, assouplissez la durée minimale pour remplir les dates restantes."])}
{optimi("<p>Notre outil de tarification dynamique ajuste vos prix selon la demande, le calendrier des événements parisiens, la saisonnalité et les annonces comparables du quartier, avec un prix plancher et un prix plafond fixés avec vous.</p>")}
""")

page("Préparer votre logement", S1, f"""
<p class="lead">La qualité du logement et de l'annonce influence directement le classement dans les résultats de recherche, les notes des voyageurs et donc les revenus.</p>
<h3>Les équipements attendus</h3>
{ul([
 "<strong>Literie</strong> : un bon matelas, des oreillers confortables, du linge de qualité hôtelière.",
 "<strong>Salle de bain</strong> : serviettes en nombre suffisant, sèche-cheveux, produits d'accueil.",
 "<strong>Cuisine</strong> : cafetière, bouilloire, vaisselle et ustensiles de base.",
 "<strong>Connexion</strong> : un wifi rapide et fiable, un espace pour travailler.",
 "<strong>Confort</strong> : chauffage efficace, occultation des fenêtres, isolation phonique si la rue est bruyante."])}
<h3>Ce qui fait la différence</h3>
{ul(["Une arrivée autonome (boîte à clés sécurisée ou serrure connectée) : les voyageurs apprécient la souplesse.",
     "Un livret d'accueil clair : accès, wifi, fonctionnement des équipements, adresses du quartier.",
     "Un rangement fermé pour vos affaires personnelles : indispensable quand vous louez votre propre logement."])}
<h3>Les photos et l'annonce</h3>
<p>Les photos sont la première chose que voit un voyageur. Des photos lumineuses, prises par un professionnel, une séquence logique (pièce principale, chambre, cuisine, salle de bain, vue) et une description précise des équipements améliorent la lisibilité de l'annonce.</p>
<h3>La sécurité</h3>
{ul(["Un détecteur de fumée est obligatoire dans tout logement : vérifiez-le avant chaque saison.", "Prévoyez une notice avec les numéros d'urgence, l'emplacement du compteur électrique et de la vanne d'eau.", "Un extincteur et une trousse de premiers secours sont vivement recommandés."])}
{warn("<p>Vérifiez votre règlement de copropriété avant tout aménagement ou toute installation sur les parties communes (boîte à clés sur la façade ou la grille, par exemple).</p>")}
{optimi("<p>Shooting photo professionnel, rédaction de l'annonce, choix des équipements mis en avant et paramétrage des plateformes font partie de la mise en ligne.</p>")}
""")

page("Gérer les voyageurs", S1, f"""
<p class="lead">La réactivité et la clarté des échanges comptent dans les notes et dans le classement des annonces. Airbnb suit notamment le taux et le délai de réponse des hôtes.</p>
<div class="cols3">
 <div class="mini"><h3>Avant l'arrivée</h3>{ul(["Message de bienvenue la veille", "Instructions d'accès claires", "Contact en cas d'urgence", "Wifi et informations pratiques"])}</div>
 <div class="mini"><h3>Pendant le séjour</h3>{ul(["Message le lendemain de l'arrivée", "Disponibilité pour les questions", "Intervention rapide en cas de problème"])}</div>
 <div class="mini"><h3>Après le départ</h3>{ul(["Demande d'évaluation", "Réponse aux avis, positifs comme négatifs", "Signalement des dommages dans le délai fixé par la plateforme"])}</div>
</div>
<h3>La sélection des voyageurs</h3>
<p>Lisez les profils et les avis laissés par d'autres hôtes, posez une question si une demande vous paraît floue (motif du séjour, nombre de personnes), et n'hésitez pas à décliner une demande qui ne correspond pas à votre logement. La réservation instantanée simplifie la gestion, mais elle se règle avec des critères adaptés.</p>
<h3>Le règlement intérieur</h3>
<p>Fixez des règles simples et visibles dans l'annonce : nombre maximal de voyageurs, heures d'arrivée et de départ, interdiction des fêtes, respect du voisinage, animaux, tabac. Des règles claires évitent la plupart des litiges.</p>
<h3>Le ménage et le linge</h3>
<p>Le ménage entre deux séjours conditionne la note de propreté, l'une des plus regardées. Prévoyez une check-list de ménage, un stock de linge de rechange et un contrôle de l'état du logement à chaque départ.</p>
<h3>Les incidents</h3>
<p>Fuite, panne, clé perdue, voisin mécontent : prévoyez à l'avance qui intervient, et avec quels contacts (plombier, serrurier, électricien). Photographiez le logement avant chaque arrivée : c'est votre preuve en cas de réclamation.</p>
{optimi("<p>Réponse aux voyageurs sous 1 heure en période d'activité, 24 h/24 pendant les séjours ; check-in et accueil, y compris les arrivées tardives ; ménage hôtelier avec linge fourni.</p>", "Nos engagements de service")}
""")

page("Assurance, copropriété et voisinage", S1, f"""
<h3>La protection des plateformes</h3>
<p>Airbnb propose aux hôtes une protection appelée AirCover, qui comprend une protection contre certains dommages et une assurance responsabilité civile. Les plafonds, les exclusions et la procédure de réclamation sont fixés par Airbnb et évoluent : lisez les conditions en vigueur. Booking.com et les autres plateformes ont leurs propres règles.</p>
{warn("<p>Une protection de plateforme ne remplace pas une assurance. Les réclamations peuvent être longues, et certains dommages sont exclus (usure normale, objets de valeur, etc.).</p>", "Limites")}
<h3>Votre assurance habitation</h3>
<p>Prévenez votre assureur que vous louez votre logement en courte durée et vérifiez que votre contrat couvre cette activité (dommages causés par les voyageurs, vol, responsabilité civile). Un défaut de déclaration peut entraîner un refus d'indemnisation. Des extensions « location saisonnière » existent chez de nombreux assureurs.</p>
<h3>Le règlement de copropriété</h3>
{ul([
 "Lisez le règlement : certaines clauses (habitation bourgeoise exclusive, par exemple) peuvent restreindre la location courte durée.",
 "Les nouveaux règlements de copropriété doivent indiquer si la location en meublé de tourisme est autorisée.",
 "Dans les copropriétés dont le règlement interdit toute activité commerciale dans les lots qui ne sont pas spécifiquement à destination commerciale, l'assemblée générale peut interdire les meublés de tourisme à la majorité des deux tiers ; les résidences principales louées occasionnellement ne sont pas concernées par cette interdiction.",
 "Informez le syndic de votre déclaration de meublé de tourisme."])}
{tip("<p>Mettez à l'abri vos objets de valeur et vos papiers avant chaque location, et faites un inventaire photographié de votre logement. Cela facilite toute déclaration de sinistre.</p>")}
<h3>Le voisinage</h3>
<p>La plupart des difficultés avec la copropriété naissent du bruit, des allées et venues et des valises dans l'escalier. Un règlement intérieur strict, une sélection attentive des voyageurs et un contact direct avec les voisins préviennent l'essentiel des conflits.</p>
""")
PG_ASSUR_TOC = "Assurance, copropriété et voisinage"

page("Exemple : un studio dans le 8e arrondissement", S1, f"""
<p class="lead">Un propriétaire occupant loue son studio pendant ses absences, dans la limite des 90 jours par an.</p>
<div class="cols2">
 <div>{table(["Le bien", ""], [["Type", f"Studio de 30{NB}m²"], ["Quartier", "Paris 8e"], ["Statut", "Résidence principale (occupée au moins 8 mois par an)"], ["Plafond légal", "90 nuits par an"]], "kv")}</div>
 <div>{table(["Les hypothèses", ""], [["Nuits louées", "75 sur 90 possibles"], ["Prix moyen par nuit", f"150{NB}€"], ["Gestion", f"Conciergerie, commission de 20{NB}%"], ["Fiscalité", "Micro-BIC, meublé non classé"]], "kv")}</div>
</div>
{ex(calc([
 (f"Recettes : 75 nuits × 150{NB}€", f"11{NB}250{NB}€"),
 (f"Commission de gestion (hypothèse de 20{NB}%)", f"− 2{NB}250{NB}€"),
 ("Consommables et petits frais", f"− 350{NB}€"),
 ("Revenu net avant impôt", f"8{NB}650{NB}€"),
 ("Impôt et prélèvements sociaux (calcul détaillé page {PG_FISC1})", f"− 3{NB}828{NB}€"),
], ("Revenu net après impôt, ordre de grandeur", f"≈ 4{NB}820{NB}€")) +
 f"<p class='small'>Le ménage est supposé refacturé aux voyageurs. La commission d'OPTIMI est de 20{NB}% en moyenne, selon le bien. Le prix moyen et le nombre de nuits louées dépendent du logement, de la saison et de vos dates d'absence : ces chiffres ne valent pas estimation pour votre bien.</p>")}
<h3>Ce que montre cet exemple</h3>
{ul([
 "Avec 90 nuits au maximum, le revenu reste un complément : il dépend surtout du prix obtenu sur les meilleures dates.",
 "La fiscalité pèse lourd en micro-BIC non classé. Le classement du meublé (abattement de 50 %) ou le régime réel peuvent réduire l'impôt : faites la comparaison.",
 "Concentrer vos absences sur les périodes les plus demandées est le premier levier."])}
""")
PG_FISC1_TOC = "Fiscalité du propriétaire occupant"

page("Check-list du propriétaire occupant", S1, checklist([
 ("Avant de vous lancer", ["Vérifier que le logement est bien votre résidence principale (au moins 8 mois par an)",
                          "Lire le règlement de copropriété et informer le syndic",
                          "Prévenir votre assureur habitation et adapter le contrat",
                          "Faire la déclaration et obtenir le numéro d'enregistrement"]),
 ("Préparer le logement", ["Ranger et désencombrer, prévoir un placard fermé", "Acheter du linge de qualité et un stock de rechange",
                           "Installer une boîte à clés ou une serrure connectée", "Rédiger le livret d'accueil", "Faire réaliser des photos professionnelles"]),
 ("Mettre en ligne", ["Créer l'annonce avec le numéro d'enregistrement", "Fixer un prix plancher et un prix plafond",
                     "Ouvrir le calendrier sur vos dates d'absence", "Rédiger le règlement intérieur"]),
 ("Suivre dans l'année", ["Compter les nuits louées sur toutes les plateformes (90 au maximum à Paris)", "Conserver les relevés des plateformes pour la déclaration",
                          "Déclarer les recettes au printemps (formulaire 2042-C-PRO)"]),
]) + optimi("<p>Nous prenons en charge ces démarches lorsque vous nous confiez votre logement. Pour savoir ce que votre bien peut rapporter sur 90 nuits, demandez une estimation gratuite.</p>"))

# ===== PROFIL 2 =====
divider(2, "Investisseur locatif", "Rentabiliser un logement dédié à la location, dans un cadre légal",
        "Vous possédez un logement qui n'est pas votre résidence principale, ou vous envisagez d'en acheter un. À Paris, la location courte durée de ce type de bien est très encadrée : le choix du bon mode de location compte autant que la fiscalité.",
        None)
S2 = "Profil 2 · Investisseur locatif"

page("Résidence secondaire à Paris : ce qui est possible", S2, f"""
<p class="lead">Le plafond de 90 jours ne concerne que les résidences principales. Pour un logement qui n'est pas votre résidence principale, la question n'est pas « combien de jours », mais « avec quelle autorisation ».</p>
<h3>Le changement d'usage</h3>
<p>Là où le régime s'applique (de plein droit à Paris et en petite couronne, sur délibération ailleurs), louer un logement de façon répétée pour de courtes durées à une clientèle de passage constitue un changement d'usage soumis à autorisation. Certaines communes, dont Paris, exigent en plus une compensation : transformer en logement un local d'une autre nature, selon les règles fixées par la Ville. La compensation a un coût élevé, variable selon l'arrondissement.</p>
<p>Depuis le 21 novembre 2024, une autorisation de changement d'usage n'est délivrée qu'à un logement dont le DPE est classé entre A et E (entre A et D à compter du 1<sup>er</sup> janvier 2034).</p>
<h3>Les solutions légales pour louer toute l'année</h3>
{table(["Solution", "Principe", "À vérifier"], [
 ["Autorisation de changement d'usage avec compensation", "Location courte durée possible toute l'année", "Coût de la compensation, DPE, copropriété"],
 ["Achat d'un bien disposant déjà d'une autorisation", "L'autorisation est attachée au local selon ses conditions", "Nature et validité exactes de l'autorisation, avec le notaire"],
 ["Bail mobilité", "Location meublée de 1 à 10 mois à un locataire en mobilité", "Encadrement des loyers, motif de mobilité"],
 ["Bail meublé classique", "Location d'un an renouvelable (9 mois pour un étudiant)", "Encadrement des loyers, DPE"],
 ["Investir dans une autre commune", "Les règles varient d'une commune à l'autre", "Régime de changement d'usage et plafond local"],
])}
{warn(f"<p>Louer en courte durée sans autorisation un logement qui n'est pas une résidence principale expose à une amende civile pouvant aller jusqu'à 100{NB}000{NB}€ par logement. Les intermédiaires qui facilitent ce manquement s'exposent aussi à des sanctions.</p>")}
{tip("<p>Avant d'acheter pour louer, faites vérifier par le notaire l'usage du local et l'existence éventuelle d'une autorisation, et lisez le règlement de copropriété. Ne bâtissez pas votre plan de financement sur des revenus de courte durée sans avoir vérifié ce point.</p>")}
""")

page("Le statut LMNP : les principes", S2, f"""
<p class="lead">Le statut de loueur en meublé non professionnel (LMNP) concerne toute personne qui loue un logement meublé sans remplir les conditions du statut professionnel. C'est le statut de la plupart des investisseurs.</p>
<h3>LMNP ou LMP ?</h3>
<p>Vous êtes loueur en meublé professionnel (LMP) si les deux conditions suivantes sont réunies ; sinon vous êtes LMNP :</p>
{ul([f"les recettes annuelles de location meublée du foyer fiscal dépassent 23{NB}000{NB}€ ;",
     "ces recettes dépassent le total des autres revenus d'activité du foyer fiscal (salaires, autres BIC, etc.)."])}
<p class="small">Source : service-public.gouv.fr, fiche « Régime fiscal du loueur en meublé professionnel (LMP) ».</p>
<h3>Le logement meublé</h3>
<p>Pour une location meublée à titre de résidence principale du locataire (bail meublé, bail mobilité), le logement doit comporter la liste minimale de meubles fixée par le décret du 31 juillet 2015 : literie, occultation des fenêtres dans les chambres, plaques de cuisson, four ou micro-ondes, réfrigérateur, vaisselle, ustensiles, table et sièges, rangements, luminaires, matériel d'entretien.</p>
<h3>Les deux régimes fiscaux</h3>
{table(["", "Micro-BIC", "Régime réel"], [
 ["Meublé de tourisme non classé", f"Abattement de 30{NB}%, recettes jusqu'à 15{NB}000{NB}€", "Sans plafond"],
 ["Meublé de tourisme classé", f"Abattement de 50{NB}%, recettes jusqu'à 77{NB}700{NB}€ (revenus 2025), 83{NB}600{NB}€ (revenus 2026)", "Sans plafond"],
 ["Location meublée classique (bail meublé, bail mobilité)", f"Abattement de 50{NB}%, recettes jusqu'à 77{NB}700{NB}€ (revenus 2025), 83{NB}600{NB}€ (revenus 2026)", "Sans plafond"],
 ["Charges", "Couvertes par l'abattement", "Déduites pour leur montant réel"],
 ["Amortissement", "Non", "Oui, bien et mobilier"],
 ["Comptabilité", "Simple", "Tenue d'une comptabilité, liasse fiscale"],
])}
{tip("<p>Avec un emprunt ou des charges importantes, le régime réel est souvent plus avantageux, grâce à la déduction des intérêts et aux amortissements. Pour un meublé de tourisme non classé au-delà de 15 000 € de recettes, il s'impose. Faites chiffrer les deux régimes par un expert-comptable.</p>")}
""")

page("L'amortissement : principe et limites", S2, f"""
<p class="lead">Au régime réel, l'amortissement permet de déduire chaque année une fraction de la valeur du bien et du mobilier, sans sortie d'argent. C'est le principal avantage fiscal du LMNP.</p>
<h3>Le principe</h3>
<p>Le prix d'acquisition est réparti entre le terrain, qui ne s'amortit pas, et les différents composants du bâti, amortis chacun sur sa durée d'utilisation. Le mobilier et les équipements s'amortissent sur des durées plus courtes.</p>
{table(["Composant", "Durée usuelle indicative"], [
 ["Terrain", "Non amortissable"], ["Gros œuvre, structure", "40 à 50 ans"], ["Façade, toiture", "20 à 30 ans"],
 ["Installations techniques (électricité, plomberie, chauffage)", "15 à 25 ans"], ["Agencements intérieurs", "10 à 15 ans"], ["Mobilier et équipements", "5 à 10 ans"],
])}
<p class="small">Les durées et la répartition par composants sont à justifier et à fixer avec votre expert-comptable.</p>
<h3>Les limites à connaître</h3>
{ul([
 "L'amortissement ne peut pas créer ni augmenter un déficit : la part non utilisée est reportée sur les années suivantes, sans limite de durée.",
 "Depuis la loi de finances 2025, les amortissements déduits sont réintégrés dans le calcul de la plus-value imposable lors de la revente (cessions à partir du 15 février 2025, sauf exceptions comme les résidences étudiantes ou seniors).",
 "Le déficit hors amortissements d'une activité LMNP n'est imputable que sur les revenus de locations meublées non professionnelles, pendant 10 ans."])}
{warn("<p>La réintégration des amortissements change le calcul pour un investisseur qui prévoit de revendre : l'économie d'impôt pendant la détention est en partie reprise à la revente. Intégrez ce point dans votre calcul de rentabilité avec votre expert-comptable.</p>")}
""")

page("Les charges déductibles au régime réel", S2, f"""
<p class="lead">Au régime réel, vous déduisez de vos recettes les charges engagées pour louer le bien. Conservez tous les justificatifs.</p>
<div class="cols2">
 <div><h3>Charges courantes</h3>{ul(["Intérêts d'emprunt et assurance emprunteur", "Charges de copropriété non récupérées", "Taxe foncière", "Assurance propriétaire non occupant", "Frais de gestion : conciergerie, agence, expert-comptable", "Ménage, linge, consommables", "Abonnements : internet, énergie si à votre charge", "Cotisation foncière des entreprises (CFE)"])}</div>
 <div><h3>Charges ponctuelles</h3>{ul(["Travaux d'entretien et de réparation", "Petit équipement de faible valeur", "Frais d'acquisition (notaire, agence) : déduits immédiatement ou incorporés au prix de revient et amortis avec le bien, au choix", "Frais de procédure et de contentieux"])}</div>
</div>
<h3>Ce qui ne se déduit pas</h3>
{ul(["Le prix d'achat du bien et les travaux d'amélioration ou d'agrandissement : ils s'amortissent.", "Le remboursement du capital de l'emprunt.", "Les dépenses personnelles sans lien avec la location."])}
<h3>Résidence principale louée occasionnellement</h3>
<p>Si vous louez votre résidence principale quelques semaines par an et optez pour le régime réel, seules les charges liées à la location, ou la quote-part correspondant à la période louée, sont déductibles. Le calcul demande de la rigueur : faites-vous accompagner.</p>
{tip("<p>Rangez vos justificatifs au fil de l'eau, par catégorie et par bien. Un dossier complet fait gagner du temps à votre expert-comptable et vous protège en cas de contrôle.</p>")}
{optimi("<p>Notre reporting mensuel détaille, bien par bien, les recettes, la commission et les frais : vous le transmettez tel quel à votre expert-comptable.</p>")}
""")

page("Le bail mobilité", S2, f"""
<p class="lead">Créé par la loi ELAN du 23 novembre 2018, le bail mobilité est un contrat de location meublée de 1 à 10 mois, non renouvelable, destiné à des locataires en mobilité. Il n'est pas soumis au plafond de jours des meublés de tourisme.</p>
<h3>Les règles principales</h3>
{ul([
 "Durée de 1 à 10 mois, non renouvelable ; la durée peut être modifiée une fois par avenant, dans la limite de 10 mois au total.",
 "Logement meublé selon la liste minimale du décret du 31 juillet 2015.",
 "Dépôt de garantie interdit ; une caution est possible (Visale, garantie privée ou garant physique).",
 "Charges au forfait.",
 "Encadrement des loyers applicable à Paris et dans les autres territoires concernés : le loyer doit respecter le loyer de référence majoré du secteur."])}
<h3>Les locataires éligibles</h3>
<p>Le locataire doit justifier d'un motif de mobilité : formation professionnelle, études supérieures, contrat d'apprentissage, stage, engagement volontaire dans le cadre d'un service civique, mutation professionnelle ou mission temporaire dans le cadre de son activité professionnelle.</p>
<h3>Le risque de requalification</h3>
<p>Si les conditions ne sont pas respectées (nouveau bail mobilité avec le même locataire, durée totale supérieure à 10 mois, motif de mobilité absent ou fictif), le contrat peut être requalifié en bail meublé classique. Conservez le justificatif du motif de mobilité et mentionnez-le dans le bail.</p>
{warn("<p>Combiner bail mobilité et location Airbnb sur un même logement demande de la prudence. Un logement loué la majeure partie de l'année en bail mobilité n'est en principe plus votre résidence principale : sa location courte durée relève alors du changement d'usage, soumis à autorisation à Paris. À valider au cas par cas.</p>", "Modèle hybride : point de vigilance")}
{tip("<p>Fiscalement, le bail mobilité est une location meublée classique : le durcissement du micro-BIC des meublés de tourisme ne s'applique pas à ses recettes.</p>")}
""")

page("Courte, moyenne ou longue durée : comparatif", S2, f"""
<p class="lead">Il n'existe pas de meilleur mode de location dans l'absolu : tout dépend du statut du logement, de son emplacement, de sa taille et du temps que vous voulez y consacrer.</p>
{table(["Critère", "Courte durée (meublé de tourisme)", "Bail mobilité", "Bail meublé classique"], [
 ["Cadre à Paris", "Résidence principale : 90 jours par an. Autre logement : changement d'usage et compensation", "1 à 10 mois, locataire en mobilité", "1 an renouvelable (9 mois pour un étudiant)"],
 ["Loyer", "Prix à la nuit, fixé librement", "Encadré (loyer de référence majoré)", "Encadré (loyer de référence majoré)"],
 ["Micro-BIC", f"30{NB}% jusqu'à 15{NB}000{NB}€ (non classé)", f"50{NB}% jusqu'à 77{NB}700{NB}€ puis 83{NB}600{NB}€", f"50{NB}% jusqu'à 77{NB}700{NB}€ puis 83{NB}600{NB}€"],
 ["Garantie du bailleur", "Selon la plateforme", "Dépôt de garantie interdit, caution possible", "Dépôt de garantie de 2 mois de loyer hors charges au maximum"],
 ["Temps de gestion", "Élevé : séjours, ménage, voyageurs", "Modéré", "Faible"],
 ["Revenus", "Variables selon la saison", "Stables pendant le bail", "Stables"],
 ["Usure du logement", "Plus rapide", "Normale", "Normale"],
 ["Récupération du logement", "Immédiate entre deux séjours", "À l'échéance du bail", "Encadrée par la loi"],
])}
<div class="cols2">
 <div><h3>La courte durée convient plutôt</h3>{ul(["Aux résidences principales louées pendant les absences", "Aux logements disposant d'une autorisation de changement d'usage", "Aux petites surfaces dans les quartiers touristiques", "Aux propriétaires prêts à déléguer la gestion"])}</div>
 <div><h3>La moyenne ou longue durée convient plutôt</h3>{ul(["Aux résidences secondaires sans autorisation", "Aux quartiers proches des écoles et des pôles d'emploi", "Aux propriétaires qui veulent des revenus réguliers", "Aux biens familiaux de grande surface"])}</div>
</div>
""")

page("La tarification dynamique", S2, f"""
<p class="lead">Un prix fixe toute l'année laisse de l'argent sur la table en période forte et vide le calendrier en période creuse. La tarification dynamique consiste à ajuster le prix de chaque nuit selon la demande.</p>
<div class="cols2">
 <div><h3>Les facteurs liés au calendrier</h3>{ul(["Saison : printemps, été, fêtes de fin d'année", "Jour de la semaine : affaires en semaine, loisirs le week-end", "Événements : salons, Fashion Weeks, concerts, compétitions", "Vacances scolaires françaises et étrangères"])}</div>
 <div><h3>Les facteurs liés au marché</h3>{ul(["Prix des annonces comparables du quartier", "Taux de remplissage du marché à une date donnée", "Délai avant l'arrivée : réservation anticipée ou de dernière minute", "Durée du séjour demandée"])}</div>
</div>
<h3>Les bonnes pratiques</h3>
{ol([
 "Fixez un prix plancher en dessous duquel vous préférez ne pas louer, en tenant compte du coût d'un séjour (ménage, linge, usure).",
 "Fixez un prix plafond réaliste pour les grandes dates, afin de ne pas décourager les réservations anticipées.",
 "Ajustez la durée minimale de séjour selon la période.",
 "Surveillez le rythme des réservations : un calendrier qui se remplit trop vite signale un prix trop bas.",
 "Revoyez vos réglages chaque mois, et avant chaque grand événement."])}
{warn("<p>Un outil de tarification ne remplace pas le jugement. Vérifiez les prix proposés avant les grandes dates, et corrigez-les si le logement a une particularité que l'outil ne voit pas (vue, terrasse, travaux dans la rue).</p>", "Garder la main")}
{tip("<p>Pour une résidence principale limitée à 90 nuits, la tarification dynamique sert surtout à vendre chaque nuit au meilleur prix, pas à remplir le calendrier. Pour un logement autorisé toute l'année, elle sert aussi à combler les périodes creuses.</p>")}
{optimi("<p>Nous utilisons un outil de tarification dynamique, réglé bien par bien avec un prix plancher et un prix plafond validés avec vous, et calé sur le calendrier des événements parisiens.</p>")}
""")

page("Diffuser votre annonce : Airbnb, Booking et les autres", S2, f"""
<p class="lead">Diffuser une annonce sur plusieurs plateformes élargit l'audience et réduit la dépendance à un seul canal. Cela demande une synchronisation rigoureuse des calendriers.</p>
{table(["Plateforme", "Clientèle", "À savoir"], [
 ["Airbnb", "Voyageurs de loisirs et d'affaires, international", "Premier canal pour la plupart des logements parisiens"],
 ["Booking.com", "Clientèle européenne et internationale, habituée de l'hôtellerie", "Réservations souvent instantanées, exigences fortes sur la qualité des informations"],
 ["Autres plateformes, selon le bien", "Selon le type de logement et la clientèle visée", "À choisir au cas par cas"],
 ["Plateformes de moyenne durée", "Étudiants, stagiaires, salariés en mission", "Pour le bail mobilité ou le meublé classique"],
])}
<p>Les frais de service varient selon la plateforme, le type de compte et la répartition des frais entre hôte et voyageur. Vérifiez-les dans les paramètres de chaque compte : ils changent régulièrement.</p>
<h3>Synchroniser les calendriers</h3>
{ul(["Un gestionnaire de canaux (channel manager) met à jour toutes les plateformes dès qu'une réservation arrive.", "Il évite les doubles réservations, qui coûtent des pénalités et des mauvaises notes.", "Il permet d'adapter les prix et les conditions à chaque plateforme."])}
{warn("<p>Pour une résidence principale à Paris, les nuits louées sur toutes les plateformes s'additionnent dans le plafond de 90 jours. Le numéro d'enregistrement doit figurer sur chaque annonce.</p>")}
{optimi("<p>Nous diffusons les annonces sur Airbnb, Booking.com et d'autres plateformes selon le bien, avec des calendriers synchronisés.</p>")}
""")

page("Déclarer une activité LMNP, étape par étape", S2, f"""
<h3>Au démarrage</h3>
{ul(["Déclarez le début de votre activité de location meublée sur le guichet unique des formalités des entreprises (formalites.entreprises.gouv.fr), dans les 15 jours qui suivent le début de la location. Vous obtenez un numéro SIRET.",
     "Choisissez votre régime fiscal : micro-BIC ou régime réel (l'option pour le réel se fait dans les délais fixés par l'administration)."])}
<h3>Le calendrier annuel</h3>
{table(["Période", "Démarche"], [
 ["Printemps (en général en mai)", "Déclaration des revenus : recettes ou résultat sur la déclaration complémentaire 2042-C-PRO"],
 ["Printemps, au régime réel", "Liasse fiscale (formulaires 2031 et annexes) transmise par voie électronique, généralement par votre expert-comptable"],
 ["Décembre", "Cotisation foncière des entreprises (CFE), selon votre situation ; l'année de création est en principe exonérée"],
 ["Au fil de l'année", "Taxe de séjour : vérifier sa collecte sur chaque canal"],
])}
<h3>Les documents à conserver</h3>
{ul(["Acte d'achat, factures de travaux et de mobilier", "Relevés annuels des plateformes", "Factures de charges : ménage, gestion, copropriété, assurance", "Tableau des amortissements", "Baux et justificatifs de mobilité pour les baux mobilité"])}
<h3>Se faire accompagner</h3>
<p>Au régime réel, un expert-comptable spécialisé en location meublée établit la liasse, le tableau d'amortissement et vous conseille sur les choix structurants. Son coût dépend du cabinet et de la complexité du dossier : demandez plusieurs devis. Il est souvent compensé par l'économie d'impôt, à vérifier sur votre cas.</p>
{tip("<p>Les seuils, les taux et les formulaires évoluent avec chaque loi de finances. Vérifiez la règle de l'année sur impots.gouv.fr ou avec votre expert-comptable avant chaque déclaration.</p>")}
""")

page("Exemple : un T2 dans le 16e arrondissement", S2, f"""
<p class="lead">Un investisseur achète un T2 à Paris 16e. Ce n'est pas sa résidence principale et le logement ne dispose pas d'autorisation de changement d'usage : la location courte durée n'est donc pas possible. Il choisit le bail mobilité.</p>
<div class="cols2">
 <div>{table(["Le bien", ""], [["Type", f"T2 de 55{NB}m², meublé"], ["Prix d'achat", f"450{NB}000{NB}€"], ["Emprunt", f"350{NB}000{NB}€ sur 20 ans à 3,3{NB}%"], ["Mensualité", f"≈ 1{NB}994{NB}€ hors assurance"]], "kv")}</div>
 <div>{table(["Les hypothèses", ""], [["Mode de location", "Bail mobilité, baux successifs"], ["Loyer hors charges", f"1{NB}600{NB}€ par mois*"], ["Occupation", "11 mois sur 12"], ["Fiscalité", "LMNP, régime réel"]], "kv")}</div>
</div>
{ex(calc([
 (f"Loyers encaissés : 11 × 1{NB}600{NB}€", f"17{NB}600{NB}€"),
 ("Frais de gestion et de mise en location (hypothèse)", f"− 1{NB}800{NB}€"),
 ("Charges de copropriété non récupérables", f"− 2{NB}400{NB}€"),
 ("Taxe foncière", f"− 1{NB}000{NB}€"),
 ("Assurance propriétaire non occupant et expert-comptable", f"− 1{NB}050{NB}€"),
 ("Intérêts d'emprunt (1<sup>re</sup> année)", f"− 11{NB}360{NB}€"),
 ("Résultat avant amortissement", f"≈ − 10{NB}€"),
 (f"Amortissement disponible (bien et mobilier, ≈ 13{NB}750{NB}€)", "reporté"),
 ("Impôt et prélèvements sociaux la 1<sup>re</sup> année", f"0{NB}€"),
 (f"Remboursement du capital (1<sup>re</sup> année)", f"− 12{NB}570{NB}€"),
], ("Effort d'épargne annuel, ordre de grandeur", f"≈ − 12{NB}580{NB}€ (≈ 1{NB}050{NB}€ par mois)")) +
 f"<p class='small'>* Le loyer doit respecter le loyer de référence majoré applicable à l'adresse : vérifiez-le sur le simulateur officiel de la Ville de Paris. Toutes les autres valeurs sont des hypothèses à remplacer par celles de votre projet.</p>")}
<h3>Ce que montre cet exemple</h3>
{ul(["À Paris, avec un fort effet de levier, un investissement locatif dégage rarement un cash-flow positif les premières années : l'intérêt est surtout patrimonial.",
     "Grâce aux amortissements, l'impôt peut être nul pendant plusieurs années ; ils seront en partie réintégrés dans la plus-value à la revente.",
     "Avec une autorisation de changement d'usage, la courte durée deviendrait possible : il faudrait alors intégrer le coût de la compensation au prix de revient."])}
""")

page("Check-list de l'investisseur locatif", S2, checklist([
 ("Avant l'achat", ["Définir le mode de location visé : courte durée autorisée, bail mobilité ou meublé classique",
                   "Vérifier avec le notaire l'usage du local et l'existence éventuelle d'une autorisation de changement d'usage",
                   "Lire le règlement de copropriété et les procès-verbaux d'assemblée générale récents",
                   "Contrôler le DPE et chiffrer les travaux éventuels",
                   "Calculer la rentabilité avec des loyers conformes à l'encadrement"]),
 ("À l'achat", ["Faire relire le compromis (conditions suspensives de financement, d'usage)", "Monter le financement avec un courtier ou votre banque",
                "Choisir le régime fiscal avec un expert-comptable"]),
 ("Mise en location", ["Déclarer le début d'activité sur le guichet unique (numéro SIRET)", "Meubler selon la liste minimale du décret du 31 juillet 2015",
                       "Souscrire une assurance propriétaire non occupant", "Préparer les baux et vérifier les justificatifs des locataires",
                       "Pour la courte durée autorisée : déclaration et numéro d'enregistrement"]),
 ("Chaque année", ["Conserver les justificatifs par bien", "Comparer à nouveau micro-BIC et régime réel", "Revoir les loyers dans le respect de l'encadrement"]),
]) + optimi("<p>Avant un achat, nous pouvons regarder avec vous le potentiel locatif du bien et le cadre qui s'applique. L'audit est gratuit et sans engagement.</p>", "Audit gratuit OPTIMI"))

# ===== PROFIL 3 =====
divider(3, "Multi-biens", "Structurer et piloter un portefeuille locatif",
        "Vous possédez plusieurs logements meublés, ou vous comptez en acquérir d'autres. Les règles de location restent les mêmes, bien par bien ; ce qui change, c'est le statut fiscal, la structure juridique et l'organisation de la gestion.",
        None)
S3 = "Profil 3 · Multi-biens"

page("Du LMNP au LMP : les seuils à connaître", S3, f"""
<p class="lead">Avec plusieurs biens, les recettes augmentent vite. Le passage au statut de loueur en meublé professionnel (LMP) n'est pas un choix : il s'applique dès que les conditions sont réunies.</p>
<h3>Les deux conditions du statut LMP</h3>
{ol([f"Les recettes annuelles de location meublée de l'ensemble du foyer fiscal dépassent 23{NB}000{NB}€ (loyers toutes taxes comprises et charges comprises, sur l'année civile).",
     "Ces recettes dépassent le montant total des autres revenus d'activité du foyer fiscal (salaires, autres BIC, etc.)."])}
<p class="small">Source : entreprendre.service-public.gouv.fr, fiche F32805, et BOFiP BOI-BIC-CHAMP-40-10.</p>
<h3>Ce qui change avec le statut LMP</h3>
{table(["Sujet", "LMNP", "LMP"], [
 ["Déficits", "Imputables uniquement sur les revenus de location meublée non professionnelle, pendant 10 ans", "Imputables sur le revenu global, sans limitation de montant"],
 ["Charges sociales", "Prélèvements sociaux sur le bénéfice", "Cotisations sociales des travailleurs indépendants"],
 ["Plus-values à la revente", "Régime des plus-values des particuliers, avec réintégration des amortissements", "Régime des plus-values professionnelles, avec exonération possible sous conditions (activité exercée depuis au moins 5 ans, seuils de recettes)"],
 ["Impôt sur la fortune immobilière", "Biens taxables", "Exonération possible au titre des biens professionnels, sous conditions"],
])}
<h3>Le cas particulier des meublés de tourisme</h3>
<p>Même sans être LMP, un loueur de meublés de tourisme dont les recettes dépassent 23{NB}000{NB}€ par an doit verser des cotisations sociales. Pour les locations meublées de longue durée, les cotisations sociales s'appliquent lorsque les recettes dépassent 23{NB}000{NB}€ et les autres revenus d'activité du foyer (source : service-public.gouv.fr, fiche F34102).</p>
{warn("<p>Le statut LMP a des avantages (déficits, plus-values, IFI) et un coût (cotisations sociales). L'arbitrage dépend de toute votre situation : faites-le modéliser chaque année par un expert-comptable.</p>")}
""")

page("Exemple : un portefeuille de 4 logements", S3, f"""
<p class="lead">Un couple salarié possède quatre logements meublés à Paris. L'exemple montre comment vérifier le statut et ce qu'il faut chiffrer, sans prétendre calculer l'impôt à la place de votre expert-comptable.</p>
{table(["Logement", "Mode de location", "Recettes annuelles (hypothèse)"], [
 ["T2, Paris 11e", "Bail mobilité", f"19{NB}000{NB}€"],
 ["T2, Paris 15e", "Bail mobilité", f"19{NB}000{NB}€"],
 ["T3, Paris 13e", "Bail meublé classique", f"19{NB}000{NB}€"],
 ["T2, Paris 9e", "Courte durée, autorisation de changement d'usage obtenue avec compensation", f"23{NB}000{NB}€"],
 ["<strong>Total</strong>", "", f"<strong>80{NB}000{NB}€</strong>"],
])}
{ex(calc([
 (f"Recettes de location meublée du foyer", f"80{NB}000{NB}€"),
 (f"Condition 1 : recettes supérieures à 23{NB}000{NB}€", "remplie"),
 (f"Autres revenus d'activité du foyer (salaires)", f"60{NB}000{NB}€"),
 ("Condition 2 : recettes supérieures aux autres revenus d'activité", "remplie"),
], ("Statut applicable", "LMP")) +
 f"<p class='small'>Loyers à vérifier au regard de l'encadrement. Pour le logement en courte durée, la commission de gestion d'OPTIMI serait de 20{NB}% en moyenne, selon le bien.</p>")}
<h3>Ce qu'il faut chiffrer avec votre expert-comptable</h3>
{ul(["Le bénéfice au régime réel, logement par logement, après amortissements.",
     "Le montant des cotisations sociales des indépendants, à comparer aux prélèvements sociaux d'un LMNP.",
     "L'intérêt d'un éventuel déficit imputable sur le revenu global les années de travaux.",
     "Le régime des plus-values en cas de revente, selon la durée de détention et le niveau de recettes.",
     "L'effet d'une variation des recettes : si les salaires du foyer augmentent, le statut peut changer d'une année sur l'autre."])}
{tip("<p>Le statut s'apprécie chaque année. Un changement de situation (départ à la retraite, baisse des salaires, nouvel achat) peut vous faire basculer de LMNP à LMP, ou l'inverse.</p>")}
""")

page("Transformer des bureaux ou des locaux en logements", S3, f"""
<p class="lead">La transformation de bureaux ou de locaux d'activité en logements attire les investisseurs : vacance de bureaux dans certains secteurs, forte demande de logements dans les zones tendues. C'est un projet technique et réglementaire, à préparer avec soin.</p>
<h3>Les étapes</h3>
{ol(["<strong>Étude de faisabilité</strong> : visite avec un architecte, étude technique, chiffrage des travaux, analyse réglementaire (urbanisme, copropriété, encadrement des loyers).",
     "<strong>Acquisition</strong> : offre et promesse de vente avec conditions suspensives (financement, autorisations).",
     "<strong>Autorisations</strong> : changement de destination auprès de la mairie, permis de construire ou déclaration préalable, accord de la copropriété si besoin.",
     "<strong>Travaux</strong> : mise aux normes d'habitation (décence, sécurité, performance énergétique).",
     "<strong>Mise en location</strong> : déclaration de début d'activité, choix du régime fiscal."])}
<h3>Les points techniques à vérifier</h3>
{ul(["Hauteur sous plafond et éclairage naturel suffisants", "Arrivées d'eau et évacuations exploitables", "Surfaces compatibles avec les normes de décence", "Isolation phonique et thermique, DPE après travaux", "Présence d'amiante (surcoût)"])}
{warn("<p>À Paris, louer en courte durée un logement qui n'est pas une résidence principale constitue un changement d'usage soumis à autorisation, et en principe à compensation. Un local transformé en logement n'échappe pas à cette règle, et les règles d'urbanisme locales peuvent encadrer la création de meublés de tourisme. Ne bâtissez pas votre plan de financement sur des revenus de courte durée sans avoir vérifié ce point avec la mairie.</p>", "Et la courte durée ?")}
{tip("<p>Les prix d'acquisition de certains locaux peuvent être attractifs, mais le coût des travaux et les délais d'autorisation pèsent lourd. Prévoyez plusieurs scénarios, dont une location en meublé classique.</p>")}
""")

page("Structurer juridiquement votre portefeuille", S3, f"""
<p class="lead">Au-delà de quelques biens, la question de la structure juridique se pose : nom propre ou société ? Il n'existe pas de réponse universelle.</p>
{table(["Structure", "Points forts", "Points d'attention"], [
 ["Nom propre (LMNP ou LMP)", "Simplicité, amortissement au régime réel", "Patrimoine personnel engagé, statut LMP subi au-delà des seuils"],
 ["SCI à l'impôt sur le revenu", "Transmission facilitée des parts", "Location meublée habituelle en principe incompatible : risque d'assujettissement à l'impôt sur les sociétés"],
 ["SCI à l'impôt sur les sociétés", "Amortissement, taux réduit d'IS sur une partie du bénéfice sous conditions", "Imposition des dividendes, plus-value calculée sur la valeur nette comptable"],
 ["SARL de famille (option IR)", "Imposition à l'impôt sur le revenu, amortissement, responsabilité limitée aux apports", "Associés de la même famille uniquement"],
 ["SAS ou SARL à l'IS", "Souplesse statutaire, activité de gestion possible", "Coûts de fonctionnement, fiscalité des dividendes"],
])}
<h3>La SARL de famille</h3>
<p>Elle réunit des associés d'une même famille (parents en ligne directe, frères et sœurs, conjoints, partenaires de PACS) et peut opter pour l'impôt sur le revenu. Elle permet d'exercer une activité de location meublée, avec amortissement au régime réel, une responsabilité limitée aux apports et une transmission organisée des parts.</p>
<h3>Les questions à se poser</h3>
{ul(["Quel est votre horizon de détention, et comptez-vous revendre ?", "Souhaitez-vous transmettre le patrimoine de votre vivant ?", "Avez-vous besoin des revenus ou souhaitez-vous les réinvestir ?", "Investissez-vous seul, en couple ou en famille ?"])}
{warn("<p>Changer de structure après coup coûte cher (droits, plus-values, frais). Consultez un avocat fiscaliste ou un notaire avant de créer une société ou d'y apporter des biens.</p>")}
""")

page("Piloter plusieurs biens au quotidien", S3, f"""
<p class="lead">Avec plusieurs logements, la charge de travail augmente plus vite que le nombre de biens : plus de voyageurs, plus de ménages, plus de calendriers, plus d'incidents.</p>
<h3>Les points de friction</h3>
{ul(["Communications avec des voyageurs à toute heure, sur plusieurs plateformes", "Coordination des équipes de ménage et du linge", "Suivi des calendriers, des prix et des plafonds de jours, bien par bien", "Suivi des baux, des loyers et des échéances pour la moyenne durée", "Consolidation des chiffres pour la comptabilité"])}
<h3>Les indicateurs à suivre chaque mois</h3>
{table(["Indicateur", "Ce qu'il mesure"], [
 ["Taux d'occupation", "Part des nuits disponibles effectivement louées"],
 ["Prix moyen par nuit louée (ADR)", "Niveau de prix obtenu"],
 ["Revenu par nuit disponible (RevPAR)", "Combinaison des deux : l'indicateur de performance le plus parlant"],
 ["Note moyenne et nombre d'avis", "Qualité perçue par les voyageurs"],
 ["Revenu net par bien", "Ce qui reste après commission, ménage et frais"],
])}
<h3>Les outils</h3>
{ul(["Un gestionnaire de canaux pour synchroniser les plateformes", "Un outil de tarification dynamique", "Un tableau de bord consolidé, bien par bien", "Des exports comptables pour votre expert-comptable"])}
{optimi("<p>Un reporting mensuel transparent, bien par bien : résultat, prix moyen par nuit, taux d'occupation, notes. Un rapport de performance envoyé avant le 5 de chaque mois et un virement automatique au propriétaire.</p>")}
""")

page("La commission et ce qu'elle couvre", S3, f"""
<p class="lead">Une commission de conciergerie se compare à ce qu'elle couvre réellement. Avant de signer, demandez la liste précise des prestations et des frais facturés en plus.</p>
<div class="price"><div class="price-n">20{NB}% en moyenne</div><div class="price-l">selon le bien : emplacement, taille, mode de location, prestations demandées. Le taux exact est fixé avec vous avant la signature.</div></div>
<h3>Ce que couvre la gestion OPTIMI</h3>
{ul(["Audit et optimisation de l'annonce : titre, séquence photos, description, équipements mis en avant",
     "Shooting photo professionnel à la mise en ligne",
     "Outil de tarification dynamique, avec prix plancher et plafond fixés avec vous",
     "Diffusion sur Airbnb, Booking.com et d'autres plateformes selon le bien",
     "Check-in et accueil des voyageurs, y compris les arrivées tardives",
     "Ménage hôtelier, linge de qualité hôtelière fourni",
     "Réponse aux voyageurs et gestion des incidents",
     "Mise en conformité : déclaration, numéro d'enregistrement, changement d'usage si le bien est éligible",
     "Reporting mensuel bien par bien"])}
<h3>Les questions à poser à toute conciergerie</h3>
{ul(["Sur quelle base la commission est-elle calculée (avant ou après frais de plateforme, ménage inclus ou non) ?", "Quels frais sont facturés en plus (ménage, linge, consommables, petites réparations) ?", "Quelle est la durée d'engagement et le préavis de résiliation ?", "Quel reporting recevez-vous, et à quelle fréquence ?"])}
<p>Vous préférez gérer vous-même ? La Méthode Rentabilité 360 vous accompagne en 4 séances pour remettre votre location sur de bons rails (2{NB}499{NB}€, ou en 4 fois : 4{NB}×{NB}625{NB}€).</p>
{optimi("<p>Mise en ligne rapide, en quelques jours après votre signature ; rapport de performance mensuel ; virement propriétaire automatique ; résiliation possible à tout moment avec un préavis de 30 jours. Les revenus dépendent du bien, du marché et de la saison : nous ne les promettons pas, nous les suivons avec vous chaque mois.</p>", "Nos engagements de service")}
""")

page("Financement et effet de levier", S3, f"""
<p class="lead">L'emprunt permet d'investir au-delà de votre épargne. Les banques connaissent bien l'investissement en location meublée, mais leurs critères se sont resserrés.</p>
<h3>Les critères des banques</h3>
{ul([f"<strong>Taux d'endettement</strong> : 35{NB}% des revenus au maximum, assurance comprise, selon la recommandation du Haut Conseil de stabilité financière, avec une marge de dérogation pour les banques.",
     "<strong>Durée</strong> : 25 ans au maximum en règle générale.",
     "<strong>Revenus locatifs</strong> : souvent retenus pour une partie seulement de leur montant (une décote d'environ 30 % est courante), selon la banque et le mode de location. Les revenus de courte durée sont parfois pris en compte avec prudence.",
     "<strong>Apport</strong> : il couvre au moins les frais de notaire dans la plupart des dossiers.",
     "<strong>Reste à vivre</strong> : apprécié par chaque banque selon votre situation."])}
<h3>Les leviers de montage</h3>
{ul(["<strong>Différé d'amortissement</strong> : ne rembourser que les intérêts pendant la période de travaux.",
     "<strong>Prêt in fine</strong> : remboursement du capital en une fois à l'échéance, en général adossé à une épargne nantie ; les intérêts, constants, restent déductibles au régime réel.",
     "<strong>Garanties</strong> : hypothèque, caution d'un organisme spécialisé, nantissement d'un placement.",
     "<strong>Société</strong> : un financement au nom d'une société suppose un dossier plus étoffé et, souvent, une caution personnelle des associés."])}
{warn("<p>L'effet de levier joue dans les deux sens. Un bien qui se loue moins bien que prévu, une hausse des charges ou un changement de réglementation pèsent directement sur votre effort d'épargne. Testez votre plan avec un scénario prudent : moins de nuits louées, loyers plafonnés, vacance entre deux baux.</p>")}
{tip("<p>Un courtier peut comparer les offres de plusieurs banques. Présentez un dossier complet : plan de financement, mode de location retenu, loyers conformes à l'encadrement, preuve que l'usage du logement le permet.</p>")}
""")

page("Check-list du propriétaire multi-biens", S3, checklist([
 ("Organisation", ["Centraliser la gestion et les documents de tous les biens", "Mettre en place un reporting mensuel consolidé",
                   "Suivre les indicateurs par bien : occupation, prix moyen, revenu par nuit disponible, notes", "Planifier le renouvellement du mobilier et les travaux"]),
 ("Conformité", ["Tenir à jour, bien par bien, le statut du logement et les autorisations", "Vérifier les numéros d'enregistrement sur toutes les annonces",
                 "Suivre les décisions des copropriétés et les évolutions réglementaires locales"]),
 ("Fiscalité", ["Vérifier chaque année le statut LMNP ou LMP", "Comparer les structures possibles avec un avocat fiscaliste ou un notaire",
                "Optimiser les amortissements par composants avec votre expert-comptable", "Anticiper la fiscalité de la revente (réintégration des amortissements)"]),
 ("Développement", ["Diversifier les modes de location pour limiter le risque réglementaire", "Tester chaque nouvel achat avec un scénario prudent",
                    "Préparer la transmission (donation, démembrement) avec un notaire"]),
]) + optimi("<p>Pour un portefeuille, nous faisons un point global sur vos biens : mode de location le plus adapté à chacun, conformité, potentiel de revenus. Contactez-nous pour un audit gratuit.</p>"))

# ===== RESSOURCES =====
S4 = "Ressources et contact"

page("Les erreurs à éviter", S4, f"""
<div class="errs">
 <div class="err"><div class="err-n">1</div><div><h3>Ignorer la réglementation</h3><p>Louer sans numéro d'enregistrement, dépasser les 90 jours à Paris pour une résidence principale, ou louer en courte durée une résidence secondaire sans autorisation de changement d'usage expose à des amendes lourdes (jusqu'à 100{NB}000{NB}€ par logement pour un changement d'usage illicite).</p></div></div>
 <div class="err"><div class="err-n">2</div><div><h3>Sous-estimer les charges</h3><p>Commission, ménage, linge, consommables, assurance, copropriété, taxe foncière, usure plus rapide du mobilier : faites un budget complet avant de comparer avec une location classique.</p></div></div>
 <div class="err"><div class="err-n">3</div><div><h3>Négliger la qualité</h3><p>Propreté, literie, équipements et réactivité font les notes ; les notes font le classement de l'annonce et donc les réservations.</p></div></div>
 <div class="err"><div class="err-n">4</div><div><h3>Garder un prix fixe</h3><p>Un prix fixe toute l'année, c'est trop bas pendant les grands événements et trop haut en période creuse.</p></div></div>
 <div class="err"><div class="err-n">5</div><div><h3>Choisir le régime fiscal par défaut</h3><p>Rester en micro-BIC sans comparer avec le régime réel peut coûter cher, surtout avec un emprunt. À l'inverse, le régime réel a un coût de gestion : comparez chaque année.</p></div></div>
 <div class="err"><div class="err-n">6</div><div><h3>Oublier la copropriété</h3><p>Une assemblée générale peut, dans certaines copropriétés, interdire les meublés de tourisme à la majorité des deux tiers. Lisez le règlement et suivez les décisions.</p></div></div>
 <div class="err"><div class="err-n">7</div><div><h3>Bâtir un achat sur des revenus de courte durée non autorisés</h3><p>À Paris, une résidence secondaire ne peut pas être louée en courte durée sans autorisation. Calculez la rentabilité avec le mode de location réellement possible.</p></div></div>
 <div class="err"><div class="err-n">8</div><div><h3>Tout gérer seul sans s'organiser</h3><p>La location courte durée demande du temps : messages, ménage, remises de clés, incidents. Organisez-vous, ou déléguez.</p></div></div>
 <div class="err"><div class="err-n">9</div><div><h3>Oublier de déclarer les recettes</h3><p>Les plateformes transmettent à l'administration fiscale les revenus perçus par leurs hôtes. Déclarez toutes vos recettes, chaque année.</p></div></div>
 <div class="err"><div class="err-n">10</div><div><h3>Négliger la sécurité</h3><p>Détecteur de fumée, notice d'urgence, installation électrique en bon état : un incident grave engage votre responsabilité.</p></div></div>
</div>
""")

page("Récapitulatif par profil", S4, f"""
<div class="recap">
 <div class="rc"><div class="prof-n">Profil 1</div><h3>Propriétaire occupant</h3>{table(["", ""], [
  ["Règle clé", "90 jours par an à Paris en résidence principale"],
  ["Démarche prioritaire", "Déclaration et numéro d'enregistrement"],
  ["Fiscalité", f"Micro-BIC (30{NB}% jusqu'à 15{NB}000{NB}€ si non classé, 50{NB}% si classé) ou régime réel"],
  ["Levier principal", "Louer aux meilleures dates, au bon prix"]], "kv")}</div>
 <div class="rc"><div class="prof-n">Profil 2</div><h3>Investisseur locatif</h3>{table(["", ""], [
  ["Règle clé", "À Paris, pas de courte durée sans changement d'usage (et en principe compensation)"],
  ["Démarche prioritaire", "Vérifier l'usage du local avant d'acheter"],
  ["Fiscalité", "LMNP, régime réel avec amortissements souvent pertinent"],
  ["Levier principal", "Choisir le bon mode de location : courte durée autorisée, bail mobilité ou meublé classique"]], "kv")}</div>
 <div class="rc"><div class="prof-n">Profil 3</div><h3>Multi-biens</h3>{table(["", ""], [
  ["Règle clé", f"Statut LMP si recettes &gt; 23{NB}000{NB}€ et &gt; autres revenus d'activité du foyer"],
  ["Démarche prioritaire", "Faire modéliser le statut et la structure par un expert"],
  ["Fiscalité", "Arbitrage LMNP / LMP, choix de structure"],
  ["Levier principal", "Gestion centralisée et indicateurs suivis chaque mois"]], "kv")}</div>
</div>
""")

page("OPTIMI en bref", S4, f"""
<p class="lead">OPTIMI gère plus de 40 logements à Paris et en Île-de-France, et accompagne plus de 200 hôtes en location courte durée.</p>
<div class="proof">
 <div class="pf"><div class="pf-n">40+</div><div class="pf-l">logements gérés à Paris et en Île-de-France</div></div>
 <div class="pf"><div class="pf-n">200+</div><div class="pf-l">hôtes accompagnés en location courte durée</div></div>
 <div class="pf"><div class="pf-n">+44{NB}%</div><div class="pf-l">de revenus nets en 12 mois · étude de cas conciergerie</div></div>
 <div class="pf"><div class="pf-n">+37{NB}%</div><div class="pf-l">de revenus nets en 11 mois · étude de cas conciergerie</div></div>
</div>
<h3>Deux études de cas réelles de la conciergerie</h3>
<div class="cols2">
 <div class="case"><h3>Appartement près des Invalides</h3><p>+44{NB}% de revenus nets sur 12 mois, de 35{NB}414{NB}€ à 50{NB}946{NB}€, dont 90{NB}% grâce aux nuits louées en plus.</p></div>
 <div class="case"><h3>Deux appartements près du Trocadéro</h3><p>+37{NB}% de revenus nets sur 11 mois.</p></div>
</div>
<p class="small">Résultats constatés sur ces biens ; ils ne préjugent pas des résultats d'un autre logement.</p>
<h3>Nos offres</h3>
{table(["Offre", "Pour qui", "Tarif"], [
 ["Conciergerie", "Vous déléguez toute la gestion de votre logement à Paris et en Île-de-France", f"20{NB}% en moyenne, selon le bien"],
 ["Méthode Rentabilité 360", "Vous gérez vous-même et voulez remettre votre location sur de bons rails, en 4 séances", f"2{NB}499{NB}€ ou en 4 fois : 4{NB}×{NB}625{NB}€"],
])}
<h3>Nos engagements de service</h3>
{ul(["Mise en ligne rapide, en quelques jours après votre signature, shooting photo inclus", "Réponse aux voyageurs sous 1 heure en période d'activité, 24 h/24 pendant les séjours", "Rapport de performance mensuel envoyé avant le 5 de chaque mois", "Virement propriétaire automatique", "Résiliation possible à tout moment avec un préavis de 30 jours"])}
<h3>Notre présence</h3>
<p>Paris et Île-de-France · Sénégal (Saly, Ngaparou) · Côte d'Ivoire (Abidjan, Assinie, en développement). Au Sénégal, la Villa MAEVA à Saly est notée 4,9 / 5 sur 127 avis.</p>
""")

page("Passez à l'action", S4, f"""
<div class="cta">
 <div class="cta-k">Estimation gratuite</div>
 <h2 class="cta-h">Que peut rapporter votre logement, dans le cadre légal qui s'applique à lui ?</h2>
 <p>Demandez une estimation ou un audit gratuit de votre bien : résultat en ligne sous 24{NB}h + audit complet personnalisé sous 72{NB}h. Sans engagement et sans frais.</p>
</div>
<div class="cols2">
 <div><h3>Ce que comprend l'audit gratuit</h3>{ul(["Une estimation des revenus possibles selon le mode de location adapté à votre bien", "Une lecture de votre annonce actuelle, si elle existe", "Un point réglementaire : statut du logement, enregistrement, copropriété", "Des recommandations concrètes pour améliorer vos revenus", "Des premières pistes fiscales, à valider avec votre expert-comptable"])}</div>
 <div><h3>Les prochaines étapes</h3>{ol(["Contactez-nous par e-mail, par téléphone ou via le formulaire d'estimation du site.", "Nous échangeons sur votre bien et votre situation.", "Vous recevez une estimation et nos recommandations.", "Si vous nous confiez votre logement : mise en ligne rapide, en quelques jours après votre signature."])}</div>
</div>
<div class="contact">
 <div class="ct-brand">OPTIMI</div>
 <div class="ct-grid">
  <div><span>Site</span>https://optimi-groupe.com</div>
  <div><span>E-mail</span>contactoptgroup@gmail.com</div>
  <div><span>Téléphone</span>+33 6 12 78 49 32</div>
  <div><span>Adresse</span>50 av. des Champs-Élysées, 75008 Paris</div>
 </div>
</div>
<div class="legal"><strong>Informations à jour au 2 décembre 2026.</strong> Ce guide a une vocation d'information générale. Il ne remplace pas un conseil juridique ou fiscal adapté à votre situation. Les règles citées évoluent : vérifiez-les auprès de votre mairie, sur service-public.gouv.fr ou impots.gouv.fr, et faites valider vos décisions par un professionnel (expert-comptable, notaire, avocat). Les exemples chiffrés sont indicatifs et non contractuels. OPTIMI ne garantit aucun niveau de revenus.</div>
""")

# ---------- numbering ----------
N_COVER, N_TOC = 1, 2
start = 3
for i, p in enumerate(pages):
    p["n"] = start + i
total = start + len(pages) - 1
byname = {p["toc"]: p["n"] for p in pages if p["toc"]}
divs = [p for p in pages if p["kind"] == "div"]
def prange(num):
    d = [p for p in pages if p["kind"] == "div" and p["num"] == num][0]
    nxt = [p for p in pages if p["n"] > d["n"] and (p["kind"] == "div" or p["section"] == S4)]
    end = (nxt[0]["n"] - 1) if nxt else total
    return d["n"], end
P = {k: prange(k) for k in (1, 2, 3)}
ressources_start = min(p["n"] for p in pages if p["section"] == S4)

repl = {"{P1}": "%d à %d" % P[1], "{P2}": "%d à %d" % P[2], "{P3}": "%d à %d" % P[3],
        "{PG_ASSUR}": str(byname[PG_ASSUR_TOC]), "{PG_FISC1}": str(byname[PG_FISC1_TOC])}
for p in pages:
    if p["kind"] == "std":
        b = p["body"]
        for k, v in repl.items():
            b = b.replace(k, v)
        p["body"] = b

# divider contents
for d in divs:
    a, b = P[d["num"]]
    d["items"] = [(p["toc"], p["n"]) for p in pages if a < p["n"] <= b and p["toc"]]
    d["range"] = (a, b)

# ---------- render ----------
def foot(n, dark=False):
    c = " dark" if dark else ""
    return f'<div class="foot{c}"><span>{FOOT}</span><span>{n}</span></div>'

def render_cover():
    return f"""<section class="page cover">
<div class="cv-top"><div class="cv-brand">OPTIMI</div><div class="cv-ed">Édition décembre 2026</div></div>
<div class="cv-mid">
 <div class="cv-k">Guide expert</div>
 <h1 class="cv-h">Airbnb à Paris<br/><em>en 2026</em></h1>
 <p class="cv-sub">Réglementation, fiscalité LMNP et LMP, stratégies de location : ce qu'il faut savoir pour louer en meublé à Paris, dans le cadre légal.</p>
 <div class="cv-prof"><span>Propriétaire occupant</span><span>Investisseur locatif</span><span>Multi-biens</span></div>
</div>
<div class="cv-bot">
 <p>Rédigé par l'équipe OPTIMI, qui gère plus de 40 logements à Paris et en Île-de-France et accompagne plus de 200 hôtes en location courte durée.</p>
 <p class="cv-date">Informations à jour au 2 décembre 2026</p>
</div>
{foot(1, True)}
</section>"""

def render_toc():
    def line(t, n, sub=False):
        return f'<div class="tl{" sub" if sub else ""}"><span class="tt">{t}</span><span class="dots"></span><span class="tn">{n}</span></div>'
    groups = [("Introduction", None, [p for p in pages if p["section"] == S0])]
    for k, name in ((1, "Profil 1 · Propriétaire occupant"), (2, "Profil 2 · Investisseur locatif"), (3, "Profil 3 · Multi-biens")):
        a, b = P[k]
        groups.append((name, (a, b), [p for p in pages if a < p["n"] <= b]))
    groups.append(("Ressources et contact", None, [p for p in pages if p["section"] == S4]))
    def grp(g):
        name, rng, ps = g
        r = f' <span class="tr">pages {rng[0]} à {rng[1]}</span>' if rng else ""
        return f'<div class="tg"><div class="tgh">{name}{r}</div>' + "".join(line(p["toc"], p["n"], True) for p in ps) + "</div>"
    left = "".join(grp(g) for g in groups[:3])
    right = "".join(grp(g) for g in groups[3:])
    return f"""<section class="page"><div class="inner">
<div class="kicker">Sommaire</div><h2 class="pt">Sommaire</h2>
<div class="toc"><div>{left}</div><div>{right}</div></div>
</div>{foot(2)}</section>"""

def render_div(d):
    a, b = d["range"]
    items = "".join(f'<div class="tl sub"><span class="tt">{t}</span><span class="dots"></span><span class="tn">{n}</span></div>' for t, n in d["items"])
    return f"""<section class="page divp"><div class="inner">
<div class="dv-num">Profil {d['num']}</div>
<h2 class="dv-h">{d['name']}</h2>
<p class="dv-tag">{d['tagline']}</p>
<div class="dv-rule"></div>
<p class="dv-intro">{d['intro']}</p>
<div class="dv-list"><div class="tgh">Dans cette partie · pages {a} à {b}</div>{items}</div>
</div>{foot(d['n'])}</section>"""

def render_std(p):
    return f"""<section class="page"><div class="inner">
<div class="kicker">{p['section']}</div><h2 class="pt">{p['title']}</h2>
{p['body']}
</div>{foot(p['n'])}</section>"""

CSS = """
@page { size: A4; margin: 0; }
:root{--papier:#f7f3ea;--papier2:#f0e9da;--carte:#fffdf8;--encre:#14233b;--encre2:#4f586c;--discret:#68708a;--trait:#e6dfcf;--marine:#14233b;--or:#b08d4c;--or-txt:#83631a;--or-bg:#f4ead6;--vert:#2b7350;--rouge:#ad3f34;--r:14px;}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact;}
html,body{margin:0;padding:0;background:var(--papier);}
body{font-family:'Inter',system-ui,sans-serif;color:var(--encre);font-size:9.6pt;line-height:1.5;}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;background:var(--papier);page-break-after:always;break-after:page;padding:17mm 18mm 0 18mm;}
.page:last-child{page-break-after:auto;break-after:auto;}
.inner{height:258mm;overflow:hidden;position:relative;}
.foot{position:absolute;left:18mm;right:18mm;bottom:9mm;border-top:1px solid var(--trait);padding-top:2.5mm;display:flex;justify-content:space-between;font-size:7.6pt;color:var(--discret);letter-spacing:.01em;}
.foot.dark{border-top-color:rgba(255,255,255,.18);color:rgba(247,243,234,.6);}
h1,h2,h3{font-family:'Fraunces',Georgia,serif;font-weight:500;color:var(--encre);margin:0;}
.kicker{font-size:7.6pt;text-transform:uppercase;letter-spacing:.14em;color:var(--or-txt);font-weight:600;margin-bottom:2mm;}
h2.pt{font-size:21pt;line-height:1.15;margin-bottom:5mm;font-weight:500;}
h3{font-size:12pt;margin:4.5mm 0 1.6mm;font-weight:600;}
p{margin:0 0 2.4mm;}
p.lead{font-size:10.6pt;color:var(--encre);line-height:1.5;margin-bottom:3.5mm;}
p.small,.small{font-size:7.9pt;color:var(--encre2);line-height:1.4;}
ul,ol{margin:0 0 2.5mm;padding-left:5mm;}
li{margin:0 0 1.1mm;}
ul li::marker{color:var(--or);}
ol li::marker{color:var(--or-txt);font-weight:600;}
strong{font-weight:600;}
table{width:100%;border-collapse:separate;border-spacing:0;margin:1.5mm 0 3mm;background:var(--carte);border:1px solid var(--trait);border-radius:10px;overflow:hidden;font-size:8.6pt;page-break-inside:avoid;}
th{background:var(--papier2);text-align:left;font-weight:600;padding:2mm 2.6mm;color:var(--encre);font-size:8.2pt;border-bottom:1px solid var(--trait);}
td{padding:1.8mm 2.6mm;border-bottom:1px solid var(--trait);vertical-align:top;color:var(--encre);}
tr:last-child td{border-bottom:none;}
table.kv thead{display:none;}
table.kv td:first-child{color:var(--encre2);width:38%;}
table.calc{font-size:8.8pt;margin:1mm 0 2mm;}
table.calc td.num{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums;}
table.calc tr.tot td{background:var(--or-bg);font-weight:600;color:var(--encre);}
.box{background:var(--carte);border:1px solid var(--trait);border-left:3px solid var(--or);border-radius:var(--r);padding:3mm 4mm 1.2mm;margin:3mm 0;page-break-inside:avoid;break-inside:avoid;box-shadow:0 10px 30px rgba(20,35,59,.05);}
.box-t{font-size:7.6pt;text-transform:uppercase;letter-spacing:.12em;font-weight:700;margin-bottom:1.4mm;color:var(--or-txt);}
.box.warn{border-left-color:var(--rouge);} .box.warn .box-t{color:var(--rouge);}
.box.opt{border-left-color:var(--marine);background:#fbf8f1;} .box.opt .box-t{color:var(--marine);}
.box.ex{border-left-color:var(--vert);} .box.ex .box-t{color:var(--vert);}
.box p{margin-bottom:1.8mm;}
.legend .box{margin:2mm 0;}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-bottom:2mm;}
.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm;margin-bottom:2mm;}
.mini{background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:1mm 3.5mm 1mm;}
.mini h3{font-size:10.5pt;margin-top:2.5mm;}
.profiles{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm;margin:2mm 0 3mm;}
.prof{background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:4mm;display:flex;flex-direction:column;}
.prof h3{margin-top:1mm;font-size:12pt;}
.prof p{font-size:8.7pt;color:var(--encre2);}
.prof ul{font-size:8.5pt;}
.prof-n{font-size:7.4pt;text-transform:uppercase;letter-spacing:.14em;color:var(--or-txt);font-weight:700;}
.prof-p{margin-top:auto;font-size:8.2pt;font-weight:600;color:var(--marine);border-top:1px solid var(--trait);padding-top:2mm;}
.ck{background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:1mm 4.5mm 2mm;margin-bottom:3.2mm;page-break-inside:avoid;}
.ck h3{margin-top:3mm;}
ul.checks{list-style:none;padding-left:0;margin:0;}
ul.checks li{display:flex;gap:2.6mm;align-items:flex-start;padding:1.1mm 0;border-bottom:1px dashed var(--trait);margin:0;}
ul.checks li:last-child{border-bottom:none;}
.sq{flex:0 0 3.4mm;height:3.4mm;border:1.2px solid var(--or);border-radius:3px;margin-top:.6mm;background:#fff;}
.toc{display:grid;grid-template-columns:1fr 1fr;gap:8mm;}
.tg{margin-bottom:4.5mm;}
.tgh{font-family:'Fraunces',Georgia,serif;font-weight:600;font-size:11pt;color:var(--encre);border-bottom:1px solid var(--or);padding-bottom:1.2mm;margin-bottom:1.5mm;}
.tgh .tr{font-family:'Inter',sans-serif;font-weight:500;font-size:7.6pt;color:var(--or-txt);margin-left:1.5mm;letter-spacing:.02em;}
.tl{display:flex;align-items:baseline;font-size:8.7pt;padding:.75mm 0;}
.tl .tt{flex:0 1 auto;}
.tl .dots{flex:1 1 auto;border-bottom:1px dotted #c9bfa9;margin:0 1.5mm;transform:translateY(-1mm);min-width:4mm;}
.tl .tn{flex:0 0 auto;font-variant-numeric:tabular-nums;color:var(--encre2);font-weight:600;}
/* cover */
.cover{background:var(--marine);color:#f7f3ea;padding:20mm 20mm 0;}
.cover .cv-top{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(176,141,76,.55);padding-bottom:5mm;}
.cv-brand{font-family:'Fraunces',Georgia,serif;font-weight:600;font-size:20pt;letter-spacing:.12em;color:#f7f3ea;}
.cv-ed{font-size:8.5pt;text-transform:uppercase;letter-spacing:.16em;color:#d3ad66;}
.cv-mid{margin-top:52mm;}
.cv-k{font-size:9pt;text-transform:uppercase;letter-spacing:.2em;color:#d3ad66;font-weight:600;margin-bottom:5mm;}
.cv-h{font-size:46pt;line-height:1.05;color:#f7f3ea;font-weight:400;}
.cv-h em{font-style:italic;color:#d3ad66;font-weight:400;}
.cv-sub{font-size:12pt;line-height:1.55;color:rgba(247,243,234,.85);max-width:140mm;margin-top:8mm;}
.cv-prof{display:flex;gap:3mm;margin-top:10mm;flex-wrap:wrap;}
.cv-prof span{border:1px solid rgba(211,173,102,.6);border-radius:999px;padding:2mm 4.5mm;font-size:9pt;color:#f7f3ea;}
.cv-bot{position:absolute;left:20mm;right:20mm;bottom:24mm;font-size:9.5pt;color:rgba(247,243,234,.8);border-top:1px solid rgba(255,255,255,.15);padding-top:5mm;}
.cv-bot p{margin:0 0 2mm;max-width:150mm;}
.cv-date{color:#d3ad66;font-size:8.5pt;letter-spacing:.06em;}
/* divider */
.divp .inner{padding-top:38mm;}
.dv-num{font-size:9pt;text-transform:uppercase;letter-spacing:.2em;color:var(--or-txt);font-weight:700;}
.dv-h{font-size:38pt;line-height:1.08;margin:4mm 0 3mm;font-weight:400;}
.dv-tag{font-family:'Fraunces',Georgia,serif;font-style:italic;font-size:15pt;color:var(--encre2);margin:0;}
.dv-rule{width:28mm;height:2px;background:var(--or);margin:9mm 0 7mm;}
.dv-intro{font-size:11pt;max-width:150mm;line-height:1.6;color:var(--encre);}
.dv-list{margin-top:10mm;background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:4mm 6mm 3mm;max-width:150mm;}
/* misc */
.price{background:var(--or-bg);border:1px solid #e8d9b8;border-radius:var(--r);padding:4mm 5mm;display:flex;gap:5mm;align-items:center;margin:2mm 0 2mm;}
.price-n{font-family:'Fraunces',Georgia,serif;font-size:19pt;font-weight:600;color:var(--or-txt);white-space:nowrap;}
.price-l{font-size:8.8pt;color:var(--encre);}
.errs{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;}
.err{background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:3.5mm 4mm;display:flex;gap:3mm;page-break-inside:avoid;}
.err h3{margin:0 0 1.2mm;font-size:10.8pt;}
.err p{font-size:8.6pt;color:var(--encre2);margin:0;}
.err-n{flex:0 0 7mm;height:7mm;border-radius:50%;background:var(--marine);color:#f7f3ea;font-family:'Fraunces',serif;font-weight:600;display:flex;align-items:center;justify-content:center;font-size:10pt;}
.recap .rc{background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:4mm 5mm 1mm;margin-bottom:5mm;page-break-inside:avoid;}
.recap h3{margin-top:1mm;font-size:13pt;}
.recap table{border:none;background:transparent;}
.proof{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin:2mm 0 2mm;}
.pf{background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:3.5mm;}
.pf-n{font-family:'Fraunces',Georgia,serif;font-size:19pt;font-weight:600;color:var(--or-txt);line-height:1.1;}
.pf-l{font-size:7.9pt;color:var(--encre2);margin-top:1mm;}
.case{background:var(--carte);border:1px solid var(--trait);border-left:3px solid var(--vert);border-radius:var(--r);padding:1mm 4mm 1mm;}
.case h3{font-size:10.8pt;margin-top:2.5mm;}
.cta{background:var(--marine);color:#f7f3ea;border-radius:var(--r);padding:7mm 8mm;margin-bottom:4mm;}
.cta-k{font-size:7.8pt;text-transform:uppercase;letter-spacing:.16em;color:#d3ad66;font-weight:700;}
.cta-h{font-size:18pt;color:#f7f3ea;line-height:1.2;margin:2mm 0 3mm;font-weight:500;}
.cta p{color:rgba(247,243,234,.85);margin:0;}
.contact{background:var(--carte);border:1px solid var(--trait);border-radius:var(--r);padding:4mm 5mm;margin:3mm 0;}
.ct-brand{font-family:'Fraunces',serif;font-weight:600;letter-spacing:.12em;font-size:12pt;margin-bottom:2mm;}
.ct-grid{display:grid;grid-template-columns:1fr 1fr;gap:2mm 6mm;font-size:9pt;}
.ct-grid span{display:block;font-size:7.2pt;text-transform:uppercase;letter-spacing:.12em;color:var(--or-txt);font-weight:700;}
.legal{font-size:7.8pt;color:var(--encre2);line-height:1.45;border-top:1px solid var(--trait);padding-top:3mm;margin-top:3mm;}
.overflow-flag{position:absolute;top:4mm;left:18mm;background:#ad3f34;color:#fff;font-size:9pt;padding:1mm 3mm;}
"""

JS = """
<script>
window.addEventListener('load',function(){
  document.querySelectorAll('.page').forEach(function(pg,i){
    var inn=pg.querySelector('.inner'); if(!inn) return;
    var b=0; Array.prototype.forEach.call(inn.children,function(c){b=Math.max(b,c.offsetTop+c.offsetHeight);});
    if(b>inn.clientHeight+1){
      var f=document.createElement('div');f.className='overflow-flag';
      f.textContent='DEBORDEMENT page '+(i+1)+' : '+(b-inn.clientHeight)+'px';pg.appendChild(f);}
    pg.setAttribute('data-spare',Math.round(inn.clientHeight-b));
  });
});
</script>"""

body = render_cover() + render_toc()
for p in pages:
    body += render_div(p) if p["kind"] == "div" else render_std(p)

doc = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"/>
<title>Guide Airbnb Paris 2026 · OPTIMI · Édition décembre 2026</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400;1,9..144,500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"/>
<style>{CSS}</style>
</head><body>
{body}
{JS}
</body></html>"""
open(OUT, "w", encoding="utf-8").write(doc)
print("pages:", total)
for p in pages:
    print(p["n"], p["kind"], p["toc"] or p.get("name"))
