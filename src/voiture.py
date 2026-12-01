# -*- coding: utf-8 -*-
"""Comparatif de location de voiture à l'aéroport de Maurice (page Suivi, onglet « Location de voiture »).
Prix « à partir de » publiés en 2026, convertis au taux du 19/10/2026 (1 € = 53,04 MUR ; 1 $ ≈ 0,89 €).
Ce ne sont pas des devis pour mai 2027."""

RELEVE = "19 octobre 2026"

HYPOTHESES = [
    "Réservé : prise à l'aéroport le vendredi 21 mai à 14 h, retour le dimanche 30 mai à 14 h, soit exactement 9 jours facturés au lieu de 10.",
    "Quatre adultes avec des sacs souples, les grosses valises restant à La Réunion : une berline ou un SUV compact suffit. Les minis (i10, Picanto) sont trop justes.",
    "Mai est un mois creux : DiscoverCars l'affiche autour de 27 $ par jour pour une économique.",
]

CHIFFRES = [
    ("Loueur local, 10 jours", "300 à 450 €"),
    ("Soit par personne", "75 à 115 €"),
    ("Loueur international", "600 à 1 000 €"),
    ("Essence, environ 45 l", "≈ 60 €"),
]

# loueur, type, véhicule, prix par jour, total 10 jours, par personne, note, recommandé
OFFRES = [
    ("Autounion, via Rentalcars", "Réservé", "Toyota Corolla Axio ou similaire, berline, boîte manuelle", "≈ 40 €", "357,21 € (9 jours)", "≈ 89 €",
     "Payé le 1ᵉʳ décembre 2026, annulation gratuite jusqu'à 48 h avant. Comptoir 11 du bâtiment des loueurs. Franchise de 488 €, caution d'environ 25 000 roupies, conducteur supplémentaire 63 € chacun. Note clients 8,3 sur 10, plus de 1 000 avis.", True),
    ("Maki", "Local", "Nissan Almera, berline", "≈ 29 €", "≈ 290 €", "≈ 73 €",
     "Assurance tous risques, kilométrage illimité, 2ᵉ conducteur, GPS et livraison inclus. Franchise et caution non publiées.", False),
    ("Maki", "Local", "Suzuki Fronx ou Vitara Brezza, SUV compact", "≈ 37 €", "≈ 375 €", "≈ 94 €",
     "Mêmes inclusions. Trustpilot 4 sur 5 (230 avis), quelques litiges sur la caution ou un modèle différent.", False),
    ("Liberta", "Local", "VW Virtus, berline", "2 000 Rs (≈ 38 €)", "≈ 380 €", "≈ 94 €",
     "Conditions d'assurance et caution non publiées.", False),
    ("Liberta", "Local", "Toyota Corolla Touring, break", "2 400 Rs (≈ 45 €)", "≈ 450 €", "≈ 113 €",
     "Très grand coffre. Conditions non publiées.", False),
    ("RosCar", "Local", "Suzuki Ertiga, 7 places", "49 $ (≈ 44 €)", "≈ 435 €", "≈ 109 €",
     "Assurance en option, prépaiement demandé.", False),
    ("First Choice", "Local, via comparateur", "Suzuki Dzire, berline", "≈ 24 €", "≈ 240 €", "≈ 60 €",
     "Le moins cher, avec une assurance de base.", False),
    ("DiscoverCars", "Comparateur", "SUV, prix d'appel", "≈ 55 €", "≈ 550 €", "≈ 138 €",
     "Moyenne du marché, tous loueurs confondus.", False),
    ("Sixt, aéroport", "International", "Suzuki Ertiga, 7 places", "≈ 98 €", "≈ 980 €", "≈ 245 €",
     "Comptoir à l'aéroport, procédures standard.", False),
]

ASSURANCE = [
    "Franchise : chez Avis, même l'assurance collision optionnelle laisse 20 000 à 30 000 roupies à votre charge (environ 380 à 570 €). Pneus, jantes et dessous de caisse ne sont jamais couverts.",
    "Caution : environ 400 € bloqués sur une carte de crédit pour une petite voiture, 700 à 800 € pour un SUV. Les cartes de débit posent souvent problème.",
    "Certaines cartes bancaires haut de gamme couvrent la franchise d'une location payée avec elles : à vérifier avant de racheter la franchise chez le loueur.",
]

RECO = ("Réservé chez Autounion, via Rentalcars, sans leur « protection complète » : la franchise est couverte par la carte Visa Ultim "
        "qui a payé la location et les billets d'avion, à condition d'inscrire tous les conducteurs sur le contrat. "
        "Les devis de Maki et du loueur conseillé par Ayesha restent à comparer : annulation gratuite jusqu'à 48 h avant la prise en charge.")

A_CONFIRMER = [
    "Carte portant la mention CREDIT, au nom du conducteur principal, pour la caution (Visa Ultim passée en débit différé)",
    "Tous les conducteurs inscrits sur le contrat, 63 € chacun",
    "Montant de la franchise (488 €) écrit sur le contrat",
    "État des lieux contradictoire avec photos, à la prise en charge et au retour",
    "Responsabilité civile incluse dans la location : la carte ne la couvre pas",
    "Carburant : plein rendu plein",
]

VOLS = ("Vols réservés chez Air Austral : aller UU104 le vendredi 21 mai, de 11 h 10 à 11 h 55 ; retour UU107 le dimanche 30 mai, "
        "de 17 h 15 à 18 h 00, fin de l'enregistrement à 16 h 30. La voiture se prend à 14 h et se rend à 14 h : "
        "un peu d'attente à l'aéroport à l'aller comme au retour, contre 9 jours facturés au lieu de 10.")

SOURCES = [
    ("Location de voiture à Maurice — DiscoverCars", "https://www.discovercars.com/en/mauritius"),
    ("Tarifs Maki Car Rental — Holidays-Mauritius.com", "https://www.holidays-mauritius.com/car-rental.html"),
    ("Flotte et tarifs — Liberta Car Hire", "https://carhire.liberta.mu/fleet/"),
    ("RosCar Mauritius", "https://roscarmauritius.com/"),
    ("First Choice, aéroport de Maurice — EconomyBookings", "https://www.economybookings.com/en/suppliers/first-choice-car-rental/mru"),
    ("Sixt, aéroport de Maurice — EconomyBookings", "https://www.economybookings.com/en/suppliers/sixt/mru"),
    ("Avis, aéroport de Maurice", "https://www.avis.com/fr/locations/af/mu/plaisance/mru"),
    ("Mauritius airport car rental guide — The Traveler (août 2026)", "https://www.thetraveler.org/mauritius-airport-car-rental-guide-insurance-deposits/"),
    ("Avis clients Maki Car Rental — Trustpilot", "https://pt.trustpilot.com/review/www.maki-car-rental.com"),
        ("Taux EUR/MUR — CurrencyConvert", "https://currencyconvert.online/eur/mur"),
]
