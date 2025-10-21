"""
Script de test pour les exercices 1-4 du TP
"""

import hashlib
import string
from collections import Counter
import itertools

# Import des fonctions du main
ALPHABET = string.ascii_letters + string.digits + string.punctuation.replace(' ', '')


def hash_to_password(hash_str: str, size: int) -> str:
    """Convertit un hash hexadécimal en mot de passe de la taille spécifiée."""
    password = ""
    for i in range(size):
        hex_pair = hash_str[(i * 2) % len(hash_str):(i * 2 + 2) % len(hash_str)]
        if len(hex_pair) < 2:
            hex_pair = hash_str[(i * 2) % len(hash_str):] + hash_str[0]
        index = int(hex_pair, 16) % len(ALPHABET)
        password += ALPHABET[index]
    return password


def generateur_mdp(mdp_maitre: str, tag: str, size: int = 8) -> str:
    """Génère un mot de passe à partir d'un mot de passe maître et d'un tag."""
    chaine = mdp_maitre + tag
    hash_hex = hashlib.sha256(chaine.encode()).hexdigest()
    return hash_to_password(hash_hex, size)


def test_exercice_1():
    """Test et analyse de l'exercice 1"""
    print("\n=== TEST EXERCICE 1 ===")
    print("Génération de 100 mots de passe avec différentes entrées")
    
    # Test 1: Même mdp, tags différents
    mdp_maitre = "MasterPassword123"
    tags = ["Unilim", "Facebook", "Gmail", "Amazon", "Netflix"]
    
    print("\nTest 1: Même mot de passe maître, tags différents")
    for tag in tags:
        mdp = generateur_mdp(mdp_maitre, tag, 8)
        print(f"  {tag:15} -> {mdp}")
    
    # Test 2: Distribution des caractères
    print("\nTest 2: Distribution des caractères sur 1000 générations")
    mdps = []
    for i in range(1000):
        mdp = generateur_mdp(f"mdp{i}", f"tag{i}", 8)
        mdps.append(mdp)
    
    all_chars = ''.join(mdps)
    char_counts = Counter(all_chars)
    
    print(f"Total de caractères: {len(all_chars)}")
    print(f"Nombre unique: {len(char_counts)}")
    print(f"Moyenne par caractère: {len(all_chars) / len(char_counts):.2f}")
    
    # Distribution des types
    majuscules = sum(1 for c in all_chars if c.isupper())
    minuscules = sum(1 for c in all_chars if c.islower())
    chiffres = sum(1 for c in all_chars if c.isdigit())
    speciaux = sum(1 for c in all_chars if not c.isalnum())
    
    total = len(all_chars)
    print(f"\nDistribution:")
    print(f"  Majuscules: {majuscules/total*100:.1f}%")
    print(f"  Minuscules: {minuscules/total*100:.1f}%")
    print(f"  Chiffres: {chiffres/total*100:.1f}%")
    print(f"  Spéciaux: {speciaux/total*100:.1f}%")
    
    # Test 3: Vérifier que SHA256 est bien utilisé
    print("\nTest 3: Vérification du hash utilisé")
    mdp = "test"
    tag = "test"
    chaine = mdp + tag
    sha256_hash = hashlib.sha256(chaine.encode()).hexdigest()
    sha1_hash = hashlib.sha1(chaine.encode()).hexdigest()
    
    print(f"SHA256: {sha256_hash[:16]}...")
    print(f"SHA1:   {sha1_hash}")
    print(f"SHA256 est plus long ({len(sha256_hash)} vs {len(sha1_hash)} hex chars)")


def test_exercice_2():
    """Test de l'exercice 2"""
    print("\n=== TEST EXERCICE 2 ===")
    print("Génération de mots de passe avec différentes tailles (1-12)")
    
    mdp_maitre = "MasterPassword"
    tag = "Unilim"
    
    for size in range(1, 13):
        mdp = generateur_mdp(mdp_maitre, tag, size)
        print(f"Size {size:2}: {mdp}")


def test_exercice_3():
    """Test de l'exercice 3"""
    print("\n=== TEST EXERCICE 3 ===")
    print("Test de stockage du mot de passe maître")
    
    MPWD_FILE = "mpwd_test.txt"
    
    # Créer et sauvegarder
    mdp_maitre = "TestMdpMaitre123"
    with open(MPWD_FILE, 'w') as f:
        f.write(mdp_maitre)
    
    # Charger
    with open(MPWD_FILE, 'r') as f:
        mdp_charge = f.read().strip()
    
    print(f"Sauvegardé: {mdp_maitre}")
    print(f"Chargé: {mdp_charge}")
    print(f"Match: {mdp_maitre == mdp_charge}")
    
    # Nettoyer
    import os
    os.remove(MPWD_FILE)


def attaque_dictionnaire_simple(mdp_cible: str, tag: str, mdp_length: int, output_length: int):
    """Attaque par dictionnaire"""
    essais = 0
    for mdp_test in itertools.product(ALPHABET, repeat=mdp_length):
        essais += 1
        mdp_test_str = ''.join(mdp_test)
        mdp_genere = generateur_mdp(mdp_test_str, tag, output_length)
        
        if mdp_genere == mdp_cible:
            return essais, mdp_test_str
    
    return essais, None


def test_exercice_4():
    """Test de l'exercice 4 - Attaque par dictionnaire"""
    print("\n=== TEST EXERCICE 4 ===")
    print("Attaque par dictionnaire")
    
    # Créer un mot de passe maître court pour les tests
    mdp_maitre_reel = "Test1234"  # 8 caractères
    
    # Générer les mots de passe cibles
    tags = ["Unilim", "Amazon", "Netflix"]
    mdps_cibles = {}
    
    print(f"\nMot de passe maître: {mdp_maitre_reel}")
    print(f"Longueur: {len(mdp_maitre_reel)} caractères\n")
    
    for tag in tags:
        mdps_cibles[tag] = generateur_mdp(mdp_maitre_reel, tag, 1)
        print(f"Mot de passe pour {tag} (N=1): {mdps_cibles[tag]}")
    
    # Attaque pour 1 tag - ATTENTION: peut être très long!
    print(f"\n--- Attaque pour 1 tag (N=1) ---")
    print(f"Note: Alphabet size = {len(ALPHABET)} caractères")
    print(f"Espace de recherche: {len(ALPHABET)}^8 = {len(ALPHABET)**8:,.0f} possibilités\n")
    
    essais_1tag, mdp_trouve = attaque_dictionnaire_simple(mdps_cibles["Unilim"], "Unilim", 8, 1)
    print(f"Essais: {essais_1tag:,}")
    if mdp_trouve:
        print(f"Mot de passe trouvé: {mdp_trouve}")
    
    # Pour les autres tests, utilisons une longueur plus courte
    print(f"\n--- Attaque pour 1 tag avec mdp de 3 caractères ---")
    mdp_maitre_court = "Test"  # 4 caractères
    mdp_cible = generateur_mdp(mdp_maitre_court, "Unilim", 1)
    print(f"Cible: {mdp_cible}")
    print(f"Espace: {len(ALPHABET)}^4 = {len(ALPHABET)**4:,.0f}\n")
    
    essais, mdp_trouve = attaque_dictionnaire_simple(mdp_cible, "Unilim", 4, 1)
    print(f"Essais: {essais:,}")
    if mdp_trouve:
        print(f"Mot de passe trouvé: {mdp_trouve}")


if __name__ == "__main__":
    test_exercice_1()
    test_exercice_2()
    test_exercice_3()
    test_exercice_4()
    
    print("\n=== TESTS TERMINÉS ===")
