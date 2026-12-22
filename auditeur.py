transactions_brutes = [
    {"id": "tx01", "reseau": " tmoney ", "montant": 5000},
    {"id": "tx02", "reseau": "Flooz", "montant": 12000},
    {"id": "tx01", "reseau": "tmoney", "montant": 5000},
    {"id": "tx03", "reseau": "Tmoney", "montant": -2000},
    {"id": "tx04", "reseau": "flooz", "montant": 3000},
    {"id": "tx05", "reseau": "Tmoney", "montant": 0},
    {"id": "tx06", "reseau": "tmoney", "montant": 10000}
]


def auditer_transactions(donnees_brutes):
    ids_vus = []
    donnees_netoyees = {"rejetees": 0}

    for tx in donnees_brutes:
        tx_id = tx["id"]
        reseau = tx["reseau"].strip().capitalize()
        montant = tx["montant"]

        if tx_id in ids_vus or montant <= 0:
            donnees_netoyees["rejetees"] += 1
        else:
            ids_vus.append(tx_id)
            if reseau in donnees_netoyees:
                donnees_netoyees[reseau] += montant
            else:
                donnees_netoyees[reseau] = montant

    return donnees_netoyees


if __name__ == "__main__":
    resultat = auditer_transactions(transactions_brutes)
    print("Bilan d'audit :", resultat)
