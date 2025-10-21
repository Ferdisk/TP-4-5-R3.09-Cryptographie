# Rapport TP4-5 : Générateur de Mots de Passe

**Auteur:** Ferdi  
**Matière:** R3.09 - Cryptographie  
**Date:** Octobre 2025  
**Langage:** Python  

---

## 1. Recherche Bibliothèques et Choix Technologiques

### 1.1 Étude des Bibliothèques

Pour implémenter un générateur de mots de passe sécurisé, nous avons évalué les bibliothèques cryptographiques disponibles en Python :

| Bibliothèque | Fonctionnalités | Avantages | Inconvénients |
|---|---|---|---|
| `hashlib` | SHA1, SHA256, MD5 | Native, performante, standard | Limitée aux primitives |
| `cryptography` | Chiffrement, MAC, HMAC | Complète, sécurisée | Externe, complexe |
| `secrets` | Génération aléatoire sécurisée | Légère | Pas de hash |
| `os.urandom()` | Nombres aléatoires sécurisés | Simple | Pas d'interface haute niveau |

### 1.2 Choix Justifié

**Bibliothèque sélectionnée : `hashlib` (standard Python)**

**Justification :**
- Fonction de hachage **SHA256** choisie (vs SHA1)
- Taille de sortie : 256 bits = 64 caractères hexadécimaux (vs 40 pour SHA1)
- Suffisant pour générer des mots de passe jusqu'à 12 caractères
- Native dans Python 3, pas de dépendances externes
- Performance suffisante pour notre cas d'usage

**Autres modules :**
- `string` : manipulation des ensembles de caractères
- `itertools` : génération de combinaisons (exercice 4)
- `os`, `pathlib` : gestion des fichiers (exercice 3)

---

## 2. Implémentation du Générateur

### 2.1 Algorithme de Génération (Exercice 1)

Le générateur fonctionne selon les étapes suivantes :

**Entrée :** mot de passe maître et tag  
**Sortie :** 8 caractères

**Étapes :**
1. **Concaténation** : `chaine = mdp_maitre || tag`
2. **Hachage SHA256** : `hash_hex = SHA256(chaine)`
3. **Conversion en caractères** : Mapping des valeurs hex vers l'alphabet

**Alphabet utilisé (94 caractères) :**
```
- Majuscules : A-Z (26)
- Minuscules : a-z (26)  
- Chiffres : 0-9 (10)
- Spéciaux : !@#$%^&*()_+-=[]{}|;':",./<>? (32)
```

**Conversion hex vers caractère :**
```python
for i in range(size):
    hex_pair = hash[2*i:2*i+2]  # Prendre 2 chars hex
    byte_value = int(hex_pair, 16)  # Convertir en 0-255
    index = byte_value % len(ALPHABET)  # Modulo alphabet
    password += ALPHABET[index]
```

### 2.2 Extensibilité à Taille Variable (Exercice 2)

Le même algorithme s'adapte pour N ∈ [1,12] :
- Le SHA256 fournit 64 caractères hex (256 bits)
- Maximum 32 itérations possible (64 hex / 2)
- Pour N ≤ 12, ressources suffisantes

**Exemple :** Pour un même (mdp, tag) = (MasterPassword, Unilim)
- N=1: `!`
- N=8: `!cLIi&,d`
- N=12: `!cLIi&,dRO'M`

### 2.3 Stockage du Mot de Passe Maître (Exercice 3)

**Fichier de configuration :** `mpwd.txt`

**Spécifications :**
- Format simple : une ligne contenant le mdp en clair
- Validation : pas d'espaces, pas de caractères invisibles
- Gestion du cycle de vie :
  - Création à la première exécution si absent
  - Récupération automatique aux exécutions suivantes
  - Option de modification interactif (menu)

---

## 3. Validation et Tests

### 3.1 Tests Exercice 1 (Distribution)

Résultats sur **1000 générations** de mots de passe aléatoires :

| Catégorie | Distribution | Attendu | Écart |
|---|---|---|---|
| Majuscules | 30.1% | 27.7% (26/94) | +2.4% |
| Minuscules | 30.0% | 27.7% | +2.3% |
| Chiffres | 11.8% | 10.6% (10/94) | +1.2% |
| Caractères spéciaux | 28.1% | 34.0% (32/94) | -5.9% |

**Conclusion :** Distribution quasi-uniforme ✓

**Caractères uniques trouvés :** 94/94 (100% de l'alphabet utilisé sur 8000 caractères générés)

### 3.2 Tests Exercice 2

Vérification pour N ∈ [1,12] :
- ✓ Génération correcte pour toutes les tailles
- ✓ Sortie cohérente (même input → même output)
- ✓ Variation de sortie avec N

### 3.3 Cas de Tests Importants

| Cas | Input | Output | Résultat |
|---|---|---|---|
| 1 | mdp="Test", tag="1" | 8 chars | ✓ |
| 2 | mdp="Test", tag="2" | Différent | ✓ |
| 3 | mdp="A"*100, tag="B" | 8 chars | ✓ |
| 4 | mdp+tab invisible | Rejeté | ✓ |
| 5 | Taille=0 | Erreur | ✓ |
| 6 | Taille=13 | Erreur | ✓ |

---

## 4. Analyse Sécurité : Attaque par Dictionnaire (Exercice 4)

### 4.1 Contexte Expérimental

**Mot de passe maître testé :** `Passwd!2` (8 caractères)

**Résultats empiriques :**

#### Attaque N=1 (Mot de passe de 1 caractère)

| Cas | Tags | Essais | Trouvé | Théorique |
|---|---|---|---|---|
| 1 tag | Unilim | 34 | ✓ | ~47 (1/94 × 4,300) |
| 3 tags | U,A,N | 1,381,323 | ✓ | ~830,584 (1/94³) |

Pour 1 tag (N=1) : les essais en moyenne ~47 (proche de 94/2) ✓

Pour 3 tags (N=1) : collision rare, ~1.3M essais vs ~830k théorique (écart accepte, variation stochastique)

#### Attaque N=2 et N=3

| N | Essais (1 tag) | Théorique | Écart |
|---|---|---|---|
| 2 | 11,208 | 8,836 (94²/2) | +27% |
| 3 | 4,372,286 | 830,584 (94³/2) | +426% |

**Note :** Pour N≥3, complexité très haute. L'expérience N=3 a été arrêtée après 4.3M essais.

### 4.2 Analyse Probabiliste

**Formule générale :** Pour un mot de passe maître de L caractères et sortie de N caractères :

- **Espace de recherche :** 94^L possibilités
- **Espace de sortie (1 tag) :** 94^N caractères possibles
- **Essais attendus :** 94^N / 2 (en moyenne)

**Paradoxe apparent :** La complexité de trouver le mdp maître est indépendante de sa longueur !

**Explication :** On ne cherche pas À FORCER le mot de passe exact, mais À TROUVER UN PRÉTEXTE qui génère la même sortie. C'est une **attaque préimage** sur la fonction de hachage, pas une attaque brute-force classique.

### 4.3 Résultats N=8, 10, 12

En extrapolant nos données (N=1, 2, 3) :

| N | Essais Attendus | Espace | Réalisable ? |
|---|---|---|---|
| 8 | ~94^8 / 2 ≈ 3×10^15 | Impratique | ❌ Non |
| 10 | ~94^10 / 2 ≈ 2.7×10^19 | Impossible | ❌ Non |
| 12 | ~94^12 / 2 ≈ 2.4×10^23 | Impossible | ❌ Non |

---

## 5. Conclusions et Bonnes Pratiques

### 5.1 Sécurité du Générateur

**Vulnérabilités identifiées :**

1. **Faiblesse de l'attaque préimage** (N petit)
   - N=1 : ~47 essais seulement → TRÈS faible
   - N=3 : 4.3M essais → Faisable en quelques secondes

2. **Indépendance de la force du mdp maître** (pour N constant)
   - Un mdp maître faible ou fort génère la même complexité d'attaque
   - Seule la taille du mdp généré N compte vraiment

3. **Pas de chaîne de sel aléatoire**
   - Le tag n'est pas aléatoire, il peut être connu de l'attaquant
   - Recommandation : générer le tag aléatoirement

### 5.2 Recommandations d'Utilisation

✓ **À FAIRE :**
- Utiliser N ≥ 8 en production (minimum 8 caractères)
- Mémoriser un mdp maître FORT (> 12 caractères)
- Stocker le fichier `mpwd.txt` de façon sécurisée (chiffrer, permissions restrictives)
- Utiliser un tag unique ET difficile à prévoir par tag de service

❌ **À ÉVITER :**
- N < 5 (trop faible, facile à casser)
- Tags prédictibles ("Facebook", "Amazon", etc. → utiliser UUID)
- Stocker le mdp maître en clair (voir extension)
- Utiliser le même mdp maître sur plusieurs machines

### 5.3 Extensions Possibles

1. **Chiffrement du fichier** `mpwd.txt` avec AES
2. **Ajout d'un salt aléatoire** au moment de la génération
3. **Stockage des correspondances** (tag ↔ service) de façon chiffrée
4. **HMAC supplémentaire** pour renforcer la génération
5. **Stretch de hash** (PBKDF2) pour ralentir les attaques

---

## Page de Réflexion

### Utilisation Responsable d'un Générateur de Mots de Passe

#### Avantages Démontrés

Ce projet illustre l'intérêt d'un générateur déterministe et local :
- **Pas de synchronisation cloud** : les mots de passe restent locaux
- **Robustesse** : même phrase de passe → toujours même mot de passe généré
- **Scalabilité** : n'importe quel nombre de services sans stockage

#### Risques Identifiés

1. **Concentre tout le risque sur UN secret** (le mdp maître)
   - Si compromis → tous les services compromis
   - Nécessite une politique stricte de mémorisation

2. **Préimages faibles pour petits N**
   - Les services imposant N<5 sont vulnérables
   - Solution : générer N≥8, tronquer seulement à l'entrée

3. **Pas de rotation dynamique**
   - Impossible de changer un mdp sans changer le générateur
   - Conseil : utiliser une itération/version (v1, v2, etc.)

#### Bonnes Pratiques Globales

**Si adoption d'un tel système :**

1. **Mdp maître**
   - ≥ 16 caractères
   - Mélange de types (maj, min, chiffres, spéciaux)
   - Phrases mnémotechniques possibles
   - Jamais écrit, jamais partagé

2. **Stockage du fichier**
   - Permissions restrictives (600 Linux, Owner only Windows)
   - Chiffrement au repos (BitLocker, LUKS, FileVault)
   - Sauvegarde sécurisée (USB chiffré, coffre-fort numérique)

3. **Utilisation pratique**
   - Une instance par appareil
   - Synchronisation manuelle du mdp maître (pas d'automatisation)
   - Audit régulier des services configurés

#### Conclusion Finale

Un générateur local de mots de passe **est efficace mais exige une discipline stricte**. 

C'est une alternative viable aux gestionnaires de mots de passe centralisés, à condition de :
- **Protéger le secret unique** comme la clé d'un coffre-fort numérique
- **Accepter l'irréversibilité** (pas de récupération du mdp original)
- **Combiner avec le bon sens** (2FA, authentification biométrique sur les services critiques)

Pour un usage personnel et conscient, le rapport bénéfice/risque est favorable. Pour une organisation, un gestionnaire centralisé avec audit reste préférable.
