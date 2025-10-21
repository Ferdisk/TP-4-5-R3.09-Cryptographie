"""
Analyse détaillée Exercice 4 - Attaque par dictionnaire
"""

import hashlib
import string
import itertools
import math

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


def attaque_dictionnaire(mdp_cible: str, tag: str, mdp_length: int, output_length: int, verbose=False):
    """Attaque par dictionnaire"""
    essais = 0
    for mdp_test in itertools.product(ALPHABET, repeat=mdp_length):
        essais += 1
        mdp_test_str = ''.join(mdp_test)
        mdp_genere = generateur_mdp(mdp_test_str, tag, output_length)
        
        if mdp_genere == mdp_cible:
            return essais, mdp_test_str
        
        if verbose and essais % 100000 == 0:
            print(f"  {essais:,} essais...", end='\r')
    
    return essais, None


def attaque_multi_tags(mdps_cibles, tags, mdp_length: int, output_length: int, verbose=False):
    """Attaque pour trouver collision sur plusieurs tags"""
    essais = 0
    for mdp_test in itertools.product(ALPHABET, repeat=mdp_length):
        essais += 1
        mdp_test_str = ''.join(mdp_test)
        
        collision = True
        for tag in tags:
            mdp_genere = generateur_mdp(mdp_test_str, tag, output_length)
            if mdp_genere != mdps_cibles[tag]:
                collision = False
                break
        
        if collision:
            return essais, mdp_test_str
        
        if verbose and essais % 100000 == 0:
            print(f"  {essais:,} essais...", end='\r')
    
    return essais, None


def analyser_complexite():
    """Analyse de complexité théorique"""
    print("=" * 80)
    print("ANALYSE DE COMPLEXITÉ - EXERCICE 4")
    print("=" * 80)
    
    alphabet_size = len(ALPHABET)
    print(f"\nAlphabet utilisé: {alphabet_size} caractères")
    print(f"  - Majuscules: 26")
    print(f"  - Minuscules: 26")
    print(f"  - Chiffres: 10")
    print(f"  - Caractères spéciaux: {alphabet_size - 62}")
    
    print("\n" + "-" * 80)
    print("PROBABILITÉ THÉORIQUE D'ATTAQUE")
    print("-" * 80)
    
    # Cas 1 tag
    print("\nCas 1: Attaque sur 1 tag (N=1)")
    print("-" * 40)
    
    for mdp_len in [8, 10, 12]:
        total_combos = alphabet_size ** mdp_len
        output_size = alphabet_size  # Chaque sortie peut être n'importe quel caractère
        
        # Probabilité: 1 / alphabet_size pour trouver le bon caractère
        prob_success = 1 / alphabet_size
        expected_tries = 1 / prob_success
        
        print(f"\nMot de passe maître de {mdp_len} caractères:")
        print(f"  Espace de recherche: {alphabet_size}^{mdp_len} = {total_combos:,}")
        print(f"  Nombre de sorties possibles (N=1): {output_size}")
        print(f"  Probabilité théorique: 1/{output_size} ≈ {prob_success*100:.2f}%")
        print(f"  Essais attendus (moyenne): {expected_tries:.0f}")
        print(f"  Essais maximum (100%): {total_combos:,}")
    
    # Cas 3 tags
    print("\n" + "-" * 40)
    print("Cas 2: Attaque sur 3 tags (N=1)")
    print("-" * 40)
    
    for mdp_len in [8, 10, 12]:
        total_combos = alphabet_size ** mdp_len
        
        # Probabilité: 1 / (alphabet_size^3) pour les 3 tags
        prob_success = 1 / (alphabet_size ** 3)
        expected_tries = 1 / prob_success
        
        print(f"\nMot de passe maître de {mdp_len} caractères:")
        print(f"  Espace de recherche: {alphabet_size}^{mdp_len} = {total_combos:,}")
        print(f"  Nombre de sorties possibles (3 tags): {output_size}^3 = {alphabet_size**3:,}")
        print(f"  Probabilité théorique: 1/{alphabet_size**3:,} ≈ {prob_success*100:.4f}%")
        print(f"  Essais attendus (moyenne): {expected_tries:.0f}")
    
    # Analyse N = 2 et N = 3
    print("\n" + "-" * 40)
    print("Cas 3: Attaque pour N=2 et N=3")
    print("-" * 40)
    
    for n in [2, 3]:
        print(f"\nPour N={n} (mot de passe de {n} caractères):")
        output_space = alphabet_size ** n
        
        for mdp_len in [8, 10]:
            total_combos = alphabet_size ** mdp_len
            prob_success = 1 / output_space
            expected_tries = 1 / prob_success
            
            print(f"  Mdp maître de {mdp_len} chars: {expected_tries:.0f} essais attendus")


def experiment_attacks():
    """Expériences pratiques d'attaques"""
    print("\n" + "=" * 80)
    print("RÉSULTATS EXPÉRIMENTAUX - ATTAQUES PAR DICTIONNAIRE")
    print("=" * 80)
    
    # Utiliser des mots de passe courts pour les tests pratiques
    mdp_maitre_8 = "Passwd!2"  # 8 caractères
    
    # N=1, 1 tag
    print("\nExérience 1: N=1, 1 tag (Unilim)")
    print("-" * 40)
    mdp_cible = generateur_mdp(mdp_maitre_8, "Unilim", 1)
    essais, mdp_trouve = attaque_dictionnaire(mdp_cible, "Unilim", 8, 1, verbose=True)
    print(f"\nCible: {mdp_cible}")
    print(f"Essais: {essais:,}")
    if mdp_trouve:
        print(f"Trouvé: {mdp_trouve}")
    print(f"Alphabet: {len(ALPHABET)}, Expected: {len(ALPHABET)}")
    
    # N=1, 3 tags
    print("\nExérience 2: N=1, 3 tags (Unilim, Amazon, Netflix)")
    print("-" * 40)
    mdps_cibles = {
        "Unilim": generateur_mdp(mdp_maitre_8, "Unilim", 1),
        "Amazon": generateur_mdp(mdp_maitre_8, "Amazon", 1),
        "Netflix": generateur_mdp(mdp_maitre_8, "Netflix", 1),
    }
    
    for tag, mdp in mdps_cibles.items():
        print(f"{tag}: {mdp}")
    
    essais, mdp_trouve = attaque_multi_tags(mdps_cibles, ["Unilim", "Amazon", "Netflix"], 8, 1, verbose=True)
    print(f"\nEssais: {essais:,}")
    if mdp_trouve:
        print(f"Trouvé: {mdp_trouve}")
    expected = len(ALPHABET) ** 3
    print(f"Alphabet^3: {expected:,}, Expected: {expected:,}")
    
    # N=2
    print("\nExérience 3: N=2, 1 tag (Unilim)")
    print("-" * 40)
    mdp_cible = generateur_mdp(mdp_maitre_8, "Unilim", 2)
    essais, mdp_trouve = attaque_dictionnaire(mdp_cible, "Unilim", 8, 2, verbose=True)
    print(f"\nCible: {mdp_cible}")
    print(f"Essais: {essais:,}")
    if mdp_trouve:
        print(f"Trouvé: {mdp_trouve}")
    print(f"Alphabet^2: {len(ALPHABET)**2:,}")
    
    # N=3
    print("\nExérience 4: N=3, 1 tag (Unilim)")
    print("-" * 40)
    mdp_cible = generateur_mdp(mdp_maitre_8, "Unilim", 3)
    essais, mdp_trouve = attaque_dictionnaire(mdp_cible, "Unilim", 8, 3, verbose=True)
    print(f"\nCible: {mdp_cible}")
    print(f"Essais: {essais:,}")
    if mdp_trouve:
        print(f"Trouvé: {mdp_trouve}")
    print(f"Alphabet^3: {len(ALPHABET)**3:,}")


if __name__ == "__main__":
    analyser_complexite()
    experiment_attacks()
