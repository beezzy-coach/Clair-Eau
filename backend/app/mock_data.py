"""Communes et analyses FACTICES servies tant que USE_MOCK_DATA=true. Valeurs inventées, plausibles."""

COMMUNES = [
    # insee, nom, code postal, département, population, lat, lon
    ("35238", "Rennes", "35000", "35", 225081, 48.1119, -1.6819),
    ("69123", "Lyon", "69001", "69", 520774, 45.7578, 4.8320),
    ("31555", "Toulouse", "31000", "31", 504078, 43.6045, 1.4440),
    ("28088", "Châteaudun", "28200", "28", 12802, 48.0708, 1.3388),
    ("29019", "Brest", "29200", "29", 139926, 48.3904, -4.4861),
    ("13055", "Marseille", "13001", "13", 873076, 43.2965, 5.3698),
    ("67482", "Strasbourg", "67000", "67", 291313, 48.5734, 7.7521),
    ("03185", "Montluçon", "03100", "03", 34000, 46.3404, 2.6035),
]

# code SANDRE, libellé, unité, limite, valeur « normale » par commune (les autres : valeur par défaut)
PARAMETERS = [
    ("1340", "Nitrates (en NO3)", "mg/L", 50.0, {"28088": 47.0, "29019": 31.0}, 14.0),
    ("1506", "Chlore libre", "mg(Cl2)/L", None, {}, 0.25),
    ("1449", "Escherichia coli /100ml", "n/(100mL)", 0.0, {}, 0.0),
    ("6276", "Total des pesticides analysés", "µg/L", 0.5, {"28088": 0.41}, 0.05),
    ("1345", "Titre hydrotimétrique (dureté)", "°f", None, {"67482": 30.0, "35238": 12.0}, 22.0),
    ("1302", "pH", "unité pH", 9.0, {}, 7.6),
    ("1382", "Plomb", "µg/L", 10.0, {"03185": 6.0}, 1.0),
]

# Restrictions sécheresse factices (niveau VigiEau par département)
RESTRICTIONS = {"28": "alerte", "31": "vigilance", "13": "alerte_renforcee", "03": "crise"}
