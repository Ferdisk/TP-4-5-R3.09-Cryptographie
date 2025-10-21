class Couleurs:
    BLEU = '\033[94m'       # Bleu
    CYAN = '\033[96m'       # Cyan / Bleu clair
    VERT = '\033[92m'       # Vert
    JAUNE = '\033[93m'      # Jaune
    ROUGE = '\033[91m'      # Rouge         # Réinitialisation (retour normal)
    GRAS = '\033[1m'        # Texte en gras
    SOULIGNE = '\033[4m'    # Texte souligné
    REINITIALISER = '\033[0m'  # Identique à FIN

    
def mdp_size_input(N: int) -> int:
    while True:
        try:
            size = int(input(f"{Couleurs.ROUGE}Entrez la taille du mot de passe (max {N}) : "))
            if 1 <= size <= N:
                return size
            else:
                print(f"La taille doit être comprise entre 1 et {N}.")
        except ValueError:
            print("Veuillez entrer un nombre entier.")
def verifchaine(chaine: str) -> bool:   
    for caractere in chaine:
        if caractere.isspace():             
            return False
        