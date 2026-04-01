import db_init
from pymongo import MongoClient
import random

client = MongoClient("mongodb://localhost:27017/")
equipe = []
attaque_joueur = 0
attaque_monstre = 0
monstre_choisi=[]
vagues = 1
#Choix des personnages
def choisir_personnages(equipe):
    if len(equipe) < 3:
        return True
    else:
        return False
    
def attack_monstre(attaque_monstre):
    attaque_monstre = [db_init.monstres[int(choix)-1]['attaque'] for choix in equipe]
    return attaque_monstre
def attack_joueur(attaque_joueur):
    attaque_joueur = [db_init.personnages[int(choix)-1]['attaque'] for choix in equipe]
    return attaque_joueur

#vagues


while choisir_personnages(equipe) == True:
    for personnages_choisi in range(3):
        print("".join([personnage['nom']+" - ATK:"+ str(personnage['attaque'])+", DEF:" +str(personnage['defense'])+ ", PV:"+str(personnage['pv'])+ "\n" for personnage in db_init.personnages]))
        choix= input("Choisir votre premier personnage (1-10): ")
        if  choix in equipe:
            print("Personnage déjà choisi, veuillez en choisir un autre.")
        else:
            equipe.append(choix),
            print("Vous avez choisi: ", db_init.personnages[int(choix)-1]['nom'])

    print("Votre équipe est composée de: ", [db_init.personnages[int(choix)-1]['nom'] for choix in equipe])

    attaque_joueur = [db_init.personnages[int(choix)-1]['attaque'] for choix in equipe]
    attaque_monstre = [db_init.monstres[0]['attaque']]
    total_joueur = sum(attaque_joueur)
    print("Total attaque joueur: ", total_joueur)
    total_monstre = sum(attaque_monstre)
    print("Total attaque monstre: ",total_monstre)

    monstre_choisi = random.choice(db_init.monstres)
    print("Vague ", vagues, ": Un ", monstre_choisi['nom'], " apparaît !")
    defense_joueur = [db_init.personnages[int(choix)-1]['defense'] for choix in equipe]
    defense_monstre = [db_init.monstres[0]['defense']]
    total_joueur = sum(defense_joueur)
    print("Total défense joueur: ", total_joueur)
    total_monstre = sum(defense_monstre)
    print("Total défense monstre: ", total_monstre)

    total_joueur = sum(attaque_joueur) - sum(defense_monstre)
    print("Dégâts infligés par le joueur: ", total_joueur)



        
