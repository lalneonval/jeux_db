import db_init
from pymongo import MongoClient
import random

client = MongoClient("mongodb://localhost:27017/")

utilisateur = ""
total_atk_joueur = 0
total_def_joueur = 0
atk_monstre = 0
def_monstre = 0
#vagues
def menu_principal():
    print("1 - lancer_le_jeu")
    print("2 - Afficher le classement")
    print("3 - Quitter")


def choisir_options():
    #tant que vrai
    while True:
    #choix
        choix = input("Choisissez une option (1-3): ")
        #vérifier si c'est un nombre
        if choix.isdigit():
            choix = int(choix)
            if choix >=1 and choix <=3:
                return choix
            True
        True
        
def user():
    global utilisateur
    while True:
    #pseu
        pseu = input("Choisissez une option pseudo: ")
        #vérifier si c'est une chaine de caractères
        if pseu.isalpha():
            pseu = str(pseu)
            utilisateur = pseu
            return utilisateur
        True
def choisir_héros():
    
        print("Lancement du jeu")
        equipe = []
        while len(equipe) < 3:
            #liste héros
            print("".join([personnage['nom']+" - ATK:"+ str(personnage['attaque'])+", DEF:" +str(personnage['defense'])+ ", PV:"+str(personnage['pv'])+ "\n" for personnage in db_init.personnages]))
            #choisir personnage
            choix_personnage= input("Choisir votre premier personnage (1-10): ")
            if  choix_personnage in equipe:
                #message erruer
                print("Personnage déjà choisi, veuillez en choisir un autre.")
            else:
                #ajout du personnage a l'équipe
                equipe.append(choix_personnage)
                print("vous avez choisi: ", db_init.personnages[int(choix_personnage)-1]['nom'])
                #lister l'équipe
                print("l'équipe est composée de: ", [db_init.personnages[int(choix)-1]['nom'] for choix in equipe])
                #choix aléatoire du monstre
                monstre_aléatoire = random.choice(db_init.monstres)
                print("Un ", monstre_aléatoire['nom'], " apparaît !")

        return equipe


def recuperer_equipe(equipe):
    return [db_init.personnages[int(choix) - 1] for choix in equipe]
def puissance_equipe(equipe):
    perso= recuperer_equipe(equipe)
    atk = sum(equipe["attaque"] for equipe in perso) 
    defen = sum(equipe["defense"] for equipe in perso)
    pv = sum(equipe["pv"] for equipe in perso)
    print("Puissance de l'équipe: ATK:", atk, "DEF:", defen, "PV:", pv)
    return atk,defen,pv

def puissance_monstre(monstre_aléatoire):
    atk_m = monstre_aléatoire["attaque"]
    defen_m = monstre_aléatoire["defense"]
    pv_m = monstre_aléatoire["pv"]
    print("Puissance du monstre: ATK:", atk_m, "DEF:", defen_m, "PV:", pv_m)
    return atk_m,defen_m,pv_m
def main():
    global equi
    menu_principal()
    #choix de l'option
    choix = choisir_options()
    #si choix 1 lancer le jeu
    if choix == 1:
        user()
        equipe = choisir_héros()
        atk, defen, pv = puissance_equipe(equipe)
        monstre_aléatoire = random.choice(db_init.monstres)
        atk_m, defen_m, pv_m = puissance_monstre(monstre_aléatoire)
        #mise en place des combats avec vagues


    #si choix 2 afficher le classement
    if choix == 2:
        print("Affichage du classement")
    #si choix 3 quitter
    if choix == 3:
        print("Quitter")
main()

'''while choisir_personnages(equipe) == True:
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
        defense_joueur = [db_init.personnages[int(choix)-1]['defense'] for choix in equipe]
        defense_monstre = sum(defense_joueur)

        print("Total attaque joueur: ", total_joueur)
        total_monstre = sum(attaque_monstre)
        print("Total défense joueur: ", defense_joueur)

        monstre_choisi = random.choice(db_init.monstres)
        print("Vague ", vagues, ": Un ", monstre_choisi['nom'], " apparaît !")
        
        defense_monstre = [db_init.monstres[0]['defense']]
        total_joueur = sum(defense_joueur)
        print("Total attaque monstre: ",total_monstre)
        total_monstre = sum(defense_monstre)
        print("Total défense monstre: ", total_monstre)

        total_joueur = sum(attaque_joueur) - sum(defense_monstre)
        print("Dégâts infligés par le joueur: ", total_joueur)'''
