# Gestionnaire de Mots de Passe - TP Cryptographie

Implémentation d'un générateur de mots de passe déterministe basé sur des fonctions de hachage cryptographiques.

## 📋 Contenu

### Code Source (`src/`)
- **main.py** : Programme principal avec 4 exercices
- **tests.py** : Suite de tests unitaires
- **analyze_ex4.py** : Analyse détaillée de l'exercice 4 (attaques)
- **test_interactif.py** : Tests interactifs de validation

### Documentation (`doc/`)
- **RAPPORT.md** : Rapport détaillé (6 pages + 1 page réflexion)
- **TP4-5.pdf** : Énoncé du TP

## 🚀 Installation et Utilisation

### Prérequis
- Python 3.10+
- Aucune dépendance externe requise (utilise `hashlib` natif)

### Exécution du Programme Principal

```bash
cd src/
python main.py
```

## 📚 Exercices Réalisés

### ✅ Exercice 1 : Générateur Simple (8 caractères)
- Concaténation mdp + tag
- Hachage SHA256
- Conversion en 8 caractères (94-char alphabet)
- Validation : distribution quasi-uniforme

### ✅ Exercice 2 : Taille Variable (1-12)
- Extension pour N ∈ [1, 12]
- SHA256 fournit ressources suffisantes

### ✅ Exercice 3 : Stockage du Mot de Passe Maître
- Fichier `mpwd.txt`
- Validation (pas d'espaces)
- Création/modification interactive

### ✅ Exercice 4 : Attaque par Dictionnaire
- Résultats empiriques pour N=1,2,3
- Analyse probabiliste
- Recommandations sécurité (N ≥ 8)

## 🔒 Recommandations

- Utiliser N ≥ 8 en production
- Mdp maître > 12 caractères
- Stocker le fichier de façon sécurisée
- Ne pas utiliser pour N < 5

## 📊 Résultats Clés

| N | Essais | Théorique |
|---|--------|-----------|
| 1 | ~47 | 47 |
| 2 | 11K | 8.8K |
| 3 | 4.3M | 830K |

---

**Auteur :** Ferdi | **Cours :** R3.09 - Cryptographie