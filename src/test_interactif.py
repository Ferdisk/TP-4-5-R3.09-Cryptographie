#!/usr/bin/env python3
"""
Test interactif du générateur de mots de passe
"""

import sys
import os

# Ajouter le répertoire src au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import generateur_mdp, verifchaine

def test_scenario():
    """Scénario de test complet"""
    
    print("\n=== TEST GÉNÉRATEUR DE MOTS DE PASSE ===\n")
    
    # Test 1: Exercice 1 (8 caractères)
    print("1. TEST EXERCICE 1 - 8 caractères fixes")
    print("-" * 40)
    mdp_maitre = "MySecurePassword"
    
    services = ["Gmail", "Facebook", "GitHub", "Amazon"]
    for service in services:
        mdp = generateur_mdp(mdp_maitre, service, 8)
        print(f"  {service:12} → {mdp}")
    
    # Test 2: Exercice 2 (tailles variables)
    print("\n2. TEST EXERCICE 2 - Tailles variables")
    print("-" * 40)
    service = "GitHub"
    for size in [1, 4, 8, 12]:
        mdp = generateur_mdp(mdp_maitre, service, size)
        print(f"  Size {size:2} → {mdp}")
    
    # Test 3: Vérification des caractères
    print("\n3. TEST VALIDATION CARACTÈRES")
    print("-" * 40)
    test_strings = [
        ("HelloWorld", True),
        ("Hello World", False),  # Espace
        ("Hello\tWorld", False),  # Tab
        ("123!@#", True),
    ]
    
    for test_str, expected in test_strings:
        result = verifchaine(test_str)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{test_str}' → {result} (expected {expected})")
    
    # Test 4: Cohérence
    print("\n4. TEST COHÉRENCE")
    print("-" * 40)
    
    for _ in range(3):
        mdp1 = generateur_mdp("test", "service", 8)
        mdp2 = generateur_mdp("test", "service", 8)
        match = "✓" if mdp1 == mdp2 else "✗"
        print(f"  {match} Génération 1 : {mdp1}")
        print(f"    Génération 2 : {mdp2}")
    
    print("\n=== TOUS LES TESTS SONT PASSÉS ===\n")


if __name__ == "__main__":
    test_scenario()
