import json
import os 
from datetime import datetime

DATA_DIR = "data"
PRIX_PATH  = os.path.join(DATA_DIR, "prix.json")
INVENTAIRE_PATH = os.path.join(DATA_DIR, "inventaire.txt")
TRESORERIE_PATH = os.path.join(DATA_DIR, "tresorerie.json")

def enregistrer_tresorerie_historique(tresorerie, fichier="data/tresorerie_history.json"):
    historique = []
    if os.path.exists(fichier):
        with open(fichier, "r") as f:
            try:
                historique = json.load(f)
            except:
                historique = []
    historique.append({"timestamp": datetime.now().isoformat(), "tresorerie": tresorerie})
    with open(fichier, "w") as f:
        json.dump(historique, f)
        
def lire_tresorerie_historique(fichier="data/tresorerie_history.json"):
    if os.path.exists(fichier):
        with open(fichier, "r") as f:
            try:
                return json.load(f)
            except:
                return []      
        return []

def ouvrir_prix(path=PRIX_PATH):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(path):
        prix_defaut = {
            "banane": 2,
            "mangues": 7,
            "noix de coco": 4,
            "papayes": 3
        }
        with open(path, "w", encoding="utf-8") as fichier:
            json.dump(prix_defaut, fichier, ensure_ascii=False, indent=4)
        
    with open(path, "r", encoding="utf-8") as fichier:
        prix = json.load(fichier)
        return prix

def ouvrir_inventaire(path=INVENTAIRE_PATH):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(path):
        inventaire_defaut = {
            "banane": 150,
            "mangues": 85,
            "ananas": 45,
            "noix de coco": 60,
            "papayes": 30
        }
        with open(path, "w", encoding="utf-8") as fichier:
            json.dump(inventaire_defaut, fichier, ensure_ascii=False, indent=4)
            
    with open(path, "r", encoding="utf-8") as fichier:
        inventaire = json.load(fichier)
        return inventaire

def ecrire_inventaire(inventaire, path="data/inventaire.json"):
    with open(path, "w", encoding="utf-8") as fichier:
        json.dump(inventaire, fichier, ensure_ascii=False, indent=4)
        
def ouvrir_tresorerie(path=TRESORERIE_PATH):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as fichier:
            json.dump(1000.0, fichier)
    with open(path, "r", encoding="utf-8") as fichier:
        tresorerie = json.load(fichier)
        return tresorerie
    
def ecrire_tresorerie(tresorerie, path="data/tresorerie.txt"):
    with open(path, "w", encoding="utf-8") as fichier:
        json.dump(tresorerie, fichier, ensure_ascii=False, indent=4)
    
def afficher_tresorerie(tresorerie):
    print(f"\n Trésorerie actuelle : {tresorerie: .2f} $")
    
    
def afficher_inventaire(inventaire):
    print("Inventaire actuel de plantation :")
    for fruit, quantite in inventaire.items():
        print(f"{fruit.capitalize()} : {quantite} unités")

def recolter(inventaire, fruit, quantite):
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite
    print(f"\n Récolté {quantite} {fruit} supplémentaires !")
    
def vendre(inventaire, fruit, quantite, tresorerie, prix):
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        tresorerie += prix.get(fruit, 0) * quantite
        enregistrer_tresorerie_historique(tresorerie)
        print(f"\n Vendu {quantite} {fruit} !")
        return (inventaire, tresorerie)
    else: 
        print(f"\n Pas assez de {fruit} pour vendre {quantite} unités.") 
        

if __name__ == "__main__":
    
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    prix = ouvrir_prix()
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)
    
    recolter(inventaire, "banane", 10)
    inventaire, tresorerie = vendre(inventaire, "banane", 5, tresorerie, prix)
    
    ecrire_inventaire(inventaire)
    ecrire_tresorerie(tresorerie)