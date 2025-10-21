import hashlib
import os
import string
import itertools

class Couleurs:
    BLEU = '\033[94m'       # Bleu
    CYAN = '\033[96m'       # Cyan / Bleu clair
    VERT = '\033[92m'       # Vert
    JAUNE = '\033[93m'      # Jaune
    ROUGE = '\033[91m'      # Rouge
    GRAS = '\033[1m'        # Texte en gras
    SOULIGNE = '\033[4m'    # Texte souligné
    REINITIALISER = '\033[0m'  # Réinitialisation


ALPHABET = string.ascii_letters + string.digits + string.punctuation.replace(' ', '')
MPWD_FILE = "mpwd.txt"


def affiche_menu():
    print(f"{Couleurs.GRAS}Menu principal{Couleurs.REINITIALISER}"
          "\n1. Exercice 1 : Générer mot de passe 8 caractères"
          "\n2. Exercice 2 : Générer mot de passe taille variable"
          "\n3. Exercice 3 : Générer avec mot de passe maître stocké"
          "\n4. Exercice 4 : Attaque par dictionnaire"
          "\n5. Quitter le programme")


def traitement_menu(mdp_maitre: str) -> None:
    while True:
        affiche_menu()
        try:
            choix = int(input("\nVotre choix : "))
        except ValueError:
            print("Entrée invalide")
            continue
        
        match choix:
            case 1:
                exercice_1()
            case 2:
                exercice_2()
            case 3:
                exercice_3()
            case 4:
                exercice_4()
            case 5:
                print("Au revoir !")
                break
            case _:
                print(f"{Couleurs.ROUGE}Choix invalide{Couleurs.REINITIALISER}")


def verifchaine(chaine: str) -> bool:
    """Renvoie False si la chaîne contient au moins un caractère invisible."""
    CARACTERES_INVISIBLES = (
        ' ',      # espace normal
        '\t',     # tabulation
        '\n',     # saut de ligne
        '\r',     # retour chariot
        '\v',     # tabulation verticale
        '\f',     # saut de page
        '\u00A0', # espace insécable (non-breaking space)
        '\u1680', # espace ogham
        '\u2000', # espace en
        '\u2001', # espace em
        '\u2002', # espace demi-en
        '\u2003', # espace 3/4 em
        '\u2004', # espace fine
        '\u2005', # espace moyenne
        '\u2006', # espace fine 3/4
        '\u2007', # espace numérique
        '\u2008', # espace ponctuation
        '\u2009', # fine espace
        '\u200A', # espace fine très petite
        '\u2028', # saut de ligne Unicode
        '\u2029', # séparateur de paragraphe
        '\u202F', # espace fine insécable (français typographique)
        '\u205F', # espace moyenne mathématique
        '\u3000', # espace idéographique (asiatique)
    )

    for caractere in chaine:
        if caractere in CARACTERES_INVISIBLES:
            return False 
    return True


def hash_to_password(hash_str: str, size: int) -> str:
    """Convertit un hash hexadécimal en mot de passe de la taille spécifiée."""
    password = ""
    for i in range(size):
        # Utiliser 2 caractères hex à la fois pour obtenir une valeur 0-255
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


def exercice_1():
    """Exercice 1 : Générer mot de passe de 8 caractères."""
    print(f"\n{Couleurs.GRAS}=== EXERCICE 1 ==={Couleurs.REINITIALISER}")
    print("Générer un mot de passe de 8 caractères")
    
    mdp_maitre = input("Entrez le mot de passe maître : ")
    while not verifchaine(mdp_maitre):
        mdp_maitre = input("Erreur : caractères invisibles détectés. Réessayez : ")
    
    tag = input("Entrez le tag : ")
    while not verifchaine(tag):
        tag = input("Erreur : caractères invisibles détectés. Réessayez : ")
    
    mdp_genere = generateur_mdp(mdp_maitre, tag, 8)
    print(f"{Couleurs.VERT}Mot de passe généré : {mdp_genere}{Couleurs.REINITIALISER}")


def exercice_2():
    """Exercice 2 : Générer mot de passe de taille variable (1-12)."""
    print(f"\n{Couleurs.GRAS}=== EXERCICE 2 ==={Couleurs.REINITIALISER}")
    print("Générer un mot de passe de taille variable (1-12)")
    
    mdp_maitre = input("Entrez le mot de passe maître : ")
    while not verifchaine(mdp_maitre):
        mdp_maitre = input("Erreur : caractères invisibles détectés. Réessayez : ")
    
    tag = input("Entrez le tag : ")
    while not verifchaine(tag):
        tag = input("Erreur : caractères invisibles détectés. Réessayez : ")
    
    while True:
        try:
            size = int(input("Entrez la taille du mot de passe (1-12) : "))
            if 1 <= size <= 12:
                break
            else:
                print("La taille doit être entre 1 et 12")
        except ValueError:
            print("Entrée invalide")
    
    mdp_genere = generateur_mdp(mdp_maitre, tag, size)
    print(f"{Couleurs.VERT}Mot de passe généré : {mdp_genere}{Couleurs.REINITIALISER}")


def charger_mdp_maitre() -> str:
    """Charge le mot de passe maître depuis le fichier ou le demande."""
    if os.path.exists(MPWD_FILE):
        try:
            with open(MPWD_FILE, 'r') as f:
                mdp = f.read().strip()
                if mdp:
                    return mdp
        except:
            pass
    
    return demander_nouveau_mdp_maitre()


def demander_nouveau_mdp_maitre() -> str:
    """Demande un nouveau mot de passe maître et le stocke."""
    print(f"{Couleurs.JAUNE}Aucun mot de passe maître trouvé.{Couleurs.REINITIALISER}")
    while True:
        mdp = input("Entrez un nouveau mot de passe maître (pas d'espaces) : ")
        if verifchaine(mdp) and ' ' not in mdp:
            sauvegarder_mdp_maitre(mdp)
            print(f"{Couleurs.VERT}Mot de passe maître sauvegardé.{Couleurs.REINITIALISER}")
            return mdp
        else:
            print(f"{Couleurs.ROUGE}Erreur : le mot de passe ne doit pas contenir d'espaces ou de caractères invisibles.{Couleurs.REINITIALISER}")


def sauvegarder_mdp_maitre(mdp: str):
    """Sauvegarde le mot de passe maître dans le fichier."""
    with open(MPWD_FILE, 'w') as f:
        f.write(mdp)


def exercice_3():
    """Exercice 3 : Générer avec mot de passe maître stocké."""
    print(f"\n{Couleurs.GRAS}=== EXERCICE 3 ==={Couleurs.REINITIALISER}")
    print("Générer mot de passe avec maître stocké")
    
    # Demander si on veut changer le mot de passe maître
    if os.path.exists(MPWD_FILE):
        reponse = input("Voulez-vous changer le mot de passe maître ? (o/n) : ").lower()
        if reponse == 'o':
            mdp_maitre = demander_nouveau_mdp_maitre()
        else:
            mdp_maitre = charger_mdp_maitre()
    else:
        mdp_maitre = charger_mdp_maitre()
    
    tag = input("Entrez le tag : ")
    while not verifchaine(tag):
        tag = input("Erreur : caractères invisibles détectés. Réessayez : ")
    
    while True:
        try:
            size = int(input("Entrez la taille du mot de passe (1-12) : "))
            if 1 <= size <= 12:
                break
            else:
                print("La taille doit être entre 1 et 12")
        except ValueError:
            print("Entrée invalide")
    
    mdp_genere = generateur_mdp(mdp_maitre, tag, size)
    print(f"{Couleurs.VERT}Mot de passe généré : {mdp_genere}{Couleurs.REINITIALISER}")


def exercice_4():
    """Exercice 4 : Attaque par dictionnaire."""
    print(f"\n{Couleurs.GRAS}=== EXERCICE 4 ==={Couleurs.REINITIALISER}")
    print("Attaque par dictionnaire")
    
    # Charger ou créer le mot de passe maître
    if os.path.exists(MPWD_FILE):
        mdp_maitre_reel = charger_mdp_maitre()
    else:
        mdp_maitre_reel = "SecurePass123"  # Pour la démo
        sauvegarder_mdp_maitre(mdp_maitre_reel)
        print(f"{Couleurs.JAUNE}Mot de passe maître créé : {mdp_maitre_reel}{Couleurs.REINITIALISER}")
    
    # Générer les mots de passe cibles
    tags_test = ["Unilim", "Amazon", "Netflix"]
    mdps_cibles = {}
    for tag in tags_test:
        mdps_cibles[tag] = generateur_mdp(mdp_maitre_reel, tag, 1)
    
    print(f"{Couleurs.CYAN}Mots de passe cibles générés :{Couleurs.REINITIALISER}")
    for tag, mdp in mdps_cibles.items():
        print(f"  {tag}: {mdp}")
    
    # Attaque pour 1 tag
    print(f"\n{Couleurs.CYAN}Attaque pour le tag 'Unilim'{Couleurs.REINITIALISER}")
    essais_1tag, mdp_trouve = attaque_dictionnaire(mdps_cibles["Unilim"], "Unilim", 10, 1)
    print(f"Essais pour 1 tag : {essais_1tag}")
    if mdp_trouve:
        print(f"{Couleurs.VERT}Mot de passe trouvé : {mdp_trouve}{Couleurs.REINITIALISER}")
    
    # Attaque pour 3 tags
    print(f"\n{Couleurs.CYAN}Attaque pour les 3 tags{Couleurs.REINITIALISER}")
    essais_3tags, mdp_trouve = attaque_dictionnaire_multi(mdps_cibles, tags_test, 10, 1)
    print(f"Essais pour 3 tags : {essais_3tags}")
    if mdp_trouve:
        print(f"{Couleurs.VERT}Mot de passe trouvé : {mdp_trouve}{Couleurs.REINITIALISER}")
    
    # Attaque pour N=2 et N=3
    for n in [2, 3]:
        print(f"\n{Couleurs.CYAN}Attaque pour N={n} (1 tag){Couleurs.REINITIALISER}")
        mdp_cible = generateur_mdp(mdp_maitre_reel, "Unilim", n)
        essais_n, mdp_trouve = attaque_dictionnaire(mdp_cible, "Unilim", 10, n)
        print(f"Essais pour N={n} : {essais_n}")


def attaque_dictionnaire(mdp_cible: str, tag: str, mdp_length: int, output_length: int):
    """Attaque par dictionnaire pour trouver le mot de passe maître."""
    essais = 0
    # Générer tous les mots de passe possibles
    for mdp_test in itertools.product(ALPHABET, repeat=mdp_length):
        essais += 1
        mdp_test_str = ''.join(mdp_test)
        mdp_genere = generateur_mdp(mdp_test_str, tag, output_length)
        
        if mdp_genere == mdp_cible:
            return essais, mdp_test_str
        
        # Afficher progression tous les 100000 essais
        if essais % 100000 == 0:
            print(f"  {essais} essais...", end='\r')
    
    return essais, None


def attaque_dictionnaire_multi(mdps_cibles, tags, mdp_length: int, output_length: int):
    """Attaque par dictionnaire pour trouver une collision sur plusieurs tags."""
    essais = 0
    # Générer tous les mots de passe possibles
    for mdp_test in itertools.product(ALPHABET, repeat=mdp_length):
        essais += 1
        mdp_test_str = ''.join(mdp_test)
        
        # Vérifier si tous les tags correspondent
        collision = True
        for tag in tags:
            mdp_genere = generateur_mdp(mdp_test_str, tag, output_length)
            if mdp_genere != mdps_cibles[tag]:
                collision = False
                break
        
        if collision:
            return essais, mdp_test_str
        
        # Afficher progression
        if essais % 100000 == 0:
            print(f"  {essais} essais...", end='\r')
    
    return essais, None


if __name__ == "__main__":
    print(f"{Couleurs.GRAS}=== Gestionnaire de Mots de Passe ==={Couleurs.REINITIALISER}\n")
    traitement_menu("")

    



    



    
    

    
    