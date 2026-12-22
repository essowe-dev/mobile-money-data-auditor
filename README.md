# mobile-money-data-auditor
Script Python de nettoyage, déduplication et audit de transactions Mobile Money.
# 📊 Mobile Money Data Auditor

Script Python permettant de nettoyer, filtrer et auditer des données brutes de transactions Mobile Money (TMoney, Flooz) avant analyse.

## 🎯 Problème résolu
Les exports bruts contiennent souvent des anomalies qui faussent les bilans financiers :
- Noms de réseaux mal formatés (espaces superflus, casse incohérente)
- Transactions en doublon (même identifiant `id`)
- Montants invalides (nuls ou négatifs)

## ⚙️ Fonctionnalités
- **Normalisation :** Nettoyage des chaînes de caractères (`.strip().capitalize()`).
- **Déduplication :** Détection et rejet des identifiants déjà traités.
- **Validation & Agrégation :** Filtrage des montants valides et calcul des totaux par opérateur.
- **Rapport d'audit :** Comptage précis des transactions rejetées.

## 🚀 Exemple d'utilisation
```python
transactions_brutes = [
    {"id": "tx01", "reseau": " tmoney ", "montant": 5000},
    {"id": "tx02", "reseau": "Flooz", "montant": 12000},
    {"id": "tx01", "reseau": "tmoney", "montant": 5000},
    {"id": "tx03", "reseau": "Tmoney", "montant": -2000},
]

# Résultat : {'rejetees': 2, 'Tmoney': 5000, 'Flooz': 12000}
```
