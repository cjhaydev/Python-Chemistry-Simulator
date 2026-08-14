"""Static reference data: polyatomic ions, valencies, naming tables."""

polyatomic_ions = {
    # Positive Ion (Cation)
    "NH4": {"name": "ammonium", "charge": 1},
    "H3O": {"name": "hydronium", "charge": 1},

    # -1 Charge
    "OH": {"name": "hydroxide", "charge": -1},
    "NO3": {"name": "nitrate", "charge": -1},
    "NO2": {"name": "nitrite", "charge": -1},
    "CN": {"name": "cyanide", "charge": -1},
    "C2H3O2": {"name": "acetate", "charge": -1},  # Pwede ring CH3COO
    "MnO4": {"name": "permanganate", "charge": -1},
    "HCO3": {"name": "bicarbonate (hydrogen carbonate)", "charge": -1},
    "HSO4": {"name": "bisulfate (hydrogen sulfate)", "charge": -1},
    "SCN": {"name": "thiocyanate", "charge": -1},

    # Halogen Oxoanions (-1)
    "ClO": {"name": "hypochlorite", "charge": -1},
    "ClO2": {"name": "chlorite", "charge": -1},
    "ClO3": {"name": "chlorate", "charge": -1},
    "ClO4": {"name": "perchlorate", "charge": -1},
    "BrO3": {"name": "bromate", "charge": -1},
    "IO3": {"name": "iodate", "charge": -1},

    # -2 Charge
    "SO4": {"name": "sulfate", "charge": -2},
    "SO3": {"name": "sulfite", "charge": -2},
    "CO3": {"name": "carbonate", "charge": -2},
    "CrO4": {"name": "chromate", "charge": -2},
    "Cr2O7": {"name": "dichromate", "charge": -2},
    "C2O4": {"name": "oxalate", "charge": -2},
    "S2O3": {"name": "thiosulfate", "charge": -2},
    "O2": {"name": "peroxide", "charge": -2},
    "SiO3": {"name": "silicate", "charge": -2},

    # -3 Charge
    "PO4": {"name": "phosphate", "charge": -3},
    "PO3": {"name": "phosphite", "charge": -3},
    "AsO4": {"name": "arsenate", "charge": -3},
}

roman = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII"}

nonmetal_name = {
    "F": "fluoride",
    "Cl": "chloride",
    "Br": "bromide",
    "I": "iodide",
    "O": "oxide",
    "S": "sulfide",
    "N": "nitride",
    "P": "phosphide",
}

normal_valency = {
    # Hydrogen
    "H": 1,
    # Group 17 - Halogens
    "F": 1, "Cl": 1, "Br": 1, "I": 1,
    # Group 16 - Chalcogens
    "O": 2, "S": 2, "Se": 2,
    # Group 15 - Pnictogens
    "N": 3, "P": 3, "As": 3,
    # Group 14 - Carbon family
    "C": 4, "Si": 4, "Ge": 4,
    # Boron group
    "B": 3, "Al": 3,
    # Some common covalent metals/metalloids
    "Be": 2, "Mg": 2, "Ca": 2,
    # Hydrogen-like nonmetals
    "Li": 1, "Na": 1, "K": 1,
}

prefixes = {
    1: "mono", 2: "di", 3: "tri", 4: "tetra", 5: "penta",
    6: "hexa", 7: "hepta", 8: "octa", 9: "nona", 10: "deca",
}

ide_names = {
    "H": "hydride", "F": "fluoride", "Cl": "chloride", "Br": "bromide", "I": "iodide",
    "O": "oxide", "S": "sulfide", "N": "nitride", "P": "phosphide", "C": "carbide",
}

DIATOMIC_ELEMENTS = ["H", "N", "O", "F", "Cl", "Br", "I"]
