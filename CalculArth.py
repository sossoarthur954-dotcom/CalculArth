import os
import time

VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
BLEU = "\033[94m"
GRAS = "\033[1m"
RESET = "\033[0m"
ROUX = "\033[31m"
GRIS = "\033[90m"
VIOLET = "\033[95m"
LIGNE = "\033[4m"

def effacerEcran():
    os.system('cls' if os.name == 'nt' else 'clear')

nM = []
nPc = []
nF = []
nS = []
nA = []
nH = []
nEp = []
nEc = []
nI = []
nPh = []


def demandeNotes(matiere):
    note = float(input("Veuillez saisir la note " + matiere))
    while note < 0 or note > 20:
        print(ROUGE + "erreur : la note doit être comprise entre 0 et 20"+ RESET)
        note = float(input("Veuillez saisir la note " + matiere + " : "))
    return note


def entrerNotes():
    math1 = demandeNotes("du premier devoir de Mathématique : ")
    math2 = demandeNotes("du second devoir de Mathématique : ")
    mathc = demandeNotes("de la composition de Mathématique : ")
    pc1 = demandeNotes("du premier devoir de Sciences Physiques : ")
    pc2 = demandeNotes("du second devoir de Sciences Physiques : ")
    pcc = demandeNotes("de la composition de Sciences Physiques : ")
    franc1 = demandeNotes("du premier devoir de Français : ")
    franc2 = demandeNotes("du second devoir de Français : ")
    francc = demandeNotes("de la composition de Français : ")
    svt1 = demandeNotes("du premier devoir de Sciences de la Vie et de la Terre : ")
    svt2 = demandeNotes("du second devoir de Sciences de la Vie et de la Terre : ")
    svt3 = demandeNotes("de la composition de Sciences de la Vie et de la Terre : ")
    angl1 = demandeNotes("du premier devoir d'Anglais : ")
    angl2 = demandeNotes("du second devoir d'Anglais : ")
    anglc = demandeNotes("de la composition d'Anglais : ")
    his1 = demandeNotes("du devoir de Histoire-Géographie : ")
    hisc = demandeNotes("de la composition de Histoire-Géographie : ")
    ec1 = demandeNotes("du devoir de Education Civique : ")
    ecc = demandeNotes("de la composition de Education Civique : ")
    eps1 = demandeNotes("N°1 d'EPS : ")
    eps2 = demandeNotes("N°2 d'EPS : ")
    epsc = demandeNotes("de la composition d'EPS : ")
    philo1 = demandeNotes("du devoir de Philosophie : ")
    philoc = demandeNotes("de la composition de Philosophie : ")
    inf1 = demandeNotes("du devoir de Informatique : ")
    infc = demandeNotes("de la composition de Informatique : ")

    nM.extend([math1, math2, mathc])
    nPc.extend([pc1, pc2, pcc])
    nF.extend([franc1, franc2, francc])
    nS.extend([svt1, svt2, svt3])
    nA.extend([angl1, angl2, anglc])
    nH.extend([his1, hisc])
    nEc.extend([ec1, ecc])
    nI.extend([inf1, infc])
    nPh.extend([philo1, philoc])
    nEp.extend([eps1, eps2, epsc])

    effacerEcran()

def coefficient() :
    math = float(input("\nQuel est votre coefficient en mathématique ? : "))
    pc = float(input("Quel est votre coefficient en sciences physique ? : "))
    franc = float(input("Quel est votre coefficient en français ? : "))
    svt = float(input("Quel est votre coefficient en sciences de la vie et de la terre ? : "))
    angl = float(input("Quel est votre coefficient en anglais ? : "))
    his = float(input("Quel est votre coefficient en histoire-géographie ? : "))
    ec = float(input("Quel est votre coefficient en éducation civique ? : "))
    inf = float(input("Quel est votre coefficient en informatique ? : "))
    philo = float(input("Quel est votre coefficient en philosophie ? : "))
    eps = float(input("Quel est votre coefficient en EPS ? : "))
    effacerEcran()

    return math, pc, franc, svt, angl, his, ec, inf, philo, eps

coefficients_calcules = None
 

def calculMoyenne():
    global coefficients_calcules
    coefficients_calcules = coefficient()
    math, pc, franc, svt, angl, his, ec, inf, philo, eps = coefficients_calcules

    nMath = (((nM[0] + nM[1]) / 2) * 0.4) + (nM[2] * 0.6)
    pMath = nMath * math
    nPcMoy = (((nPc[0] + nPc[1]) / 2) * 0.4) + (nPc[2] * 0.6)
    pPc = nPcMoy * pc
    nFranc = (((nF[0] + nF[1]) / 2) * 0.4) + (nF[2] * 0.6)
    pFranc = nFranc * franc
    nSvt = (((nS[0] + nS[1]) / 2) * 0.4) + (nS[2] * 0.6)
    pSvt = nSvt * svt
    nHis = (nH[0] * 0.4) + (nH[1] * 0.6)
    pHis = nHis * his
    nEcMoy = (nEc[0] * 0.4) + (nEc[1] * 0.6)
    pEc = nEcMoy * ec
    nInf = (nI[0] * 0.4) + (nI[1] * 0.6)
    pInf = nInf * inf
    nPhilo = (nPh[0] * 0.4) + (nPh[1] * 0.6)
    pPhilo = nPhilo * philo
    nEps = (((nEp[0] + nEp[1]) / 2) * 0.4) + (nEp[2] * 0.6)
    pEps = nEps * eps
    nAngl = (((nA[0] + nA[1]) / 2) * 0.4) + (nA[2] * 0.6)
    pAngl = nAngl * angl

    points = pMath + pPc + pFranc + pSvt + pHis + pEc + pInf + pPhilo + pEps + pAngl
    total_coefficients = math + pc + franc + svt + angl + his + ec + inf + philo + eps
    moy = points / total_coefficients if total_coefficients != 0 else 0

    print("calcul de la moyenne en cours...")
    time.sleep(1.5)
    effacerEcran()

    return points, moy

def affichage():
    points, moy = calculMoyenne()
    print(GRAS + JAUNE +"TOTAL : ", round(points, 2))
    print("MOYENNE : ", round(moy, 2))

    if moy == 20:
        print("Mention : Honnorable")
    elif moy >= 18:
        print("Mention : Excellente")
    elif moy >= 16:
        print("Mention : Très bien")
    elif moy >= 14:
        print("Mention : Bien")
    elif moy >= 12:
        print("Mention : Assez bien")
    elif moy >= 10:
        print("Mention : Passable")
    else:
        print("Mention : Insuffisante" + RESET)



nom = input("Veuillez renseignez votre nom : ")
effacerEcran()
print(GRAS + "SOYEZ LE BIENVENUE,", nom + RESET)

choix = ""
while choix.lower() != "2":
    print(GRAS + "\n1. Calculer ma moyenne")

    print("2. Quitter" + RESET)

    choix = input("\nComment puis-je vous aider (1 ou 2) : ")
    effacerEcran()

    if choix == "1":
        nM.clear()
        nPc.clear()
        nF.clear()
        nS.clear() 
        nA.clear()
        nH.clear()
        nEp.clear()
        nEc.clear()
        nI.clear()
        nPh.clear()
        entrerNotes()
        affichage()
        rep = input(RESET +"\nSouhaitez-vous voir les statistiques du trimestre (oui/non) ? : ").strip().lower()
        if rep == "oui":

            print("génération en cours...")
            time.sleep(1.5)
            effacerEcran()

            def moyenne_devoirs(notes):
                if len(notes) == 2:
                    return notes[0] * 0.4 + notes[1] * 0.6
                return ((notes[0] + notes[1]) / 2) * 0.4 + (notes[2] * 0.6)

            math, pc, franc, svt, angl, his, ec, inf, philo, eps = coefficients_calcules
            sujets = (
                ("Mathématiques", nM, math),
                ("Sciences physiques", nPc, pc),
                ("Français", nF, franc),
                ("Sciences de la Vie et de la Terre", nS, svt),
                ("Anglais", nA, angl),
                ("Histoire-Géographie", nH, his),
                ("Éducation civique", nEc, ec),
                ("Informatique", nI, inf),
                ("Philosophie", nPh, philo),
                ("EPS", nEp, eps),
            )

            effacerEcran()

            print(GRAS + BLEU +"\nStatistiques du trimestre" + RESET)
            for nom_sujet, notes, coefficient in sujets:
                if len(notes) == 2:
                    moyenne_devoir = notes[0]
                    composition = notes[1]
                elif len(notes) == 3:
                    moyenne_devoir = (notes[0] + notes[1]) / 2
                    composition = notes[2]
                else:
                    continue

                moyenne_trimestre = moyenne_devoirs(notes)
                points = moyenne_trimestre * coefficient
                print(GRAS + "\n  "+ LIGNE + nom_sujet + "" + RESET)
                print(GRAS + "  Moyenne des devoirs :", moyenne_devoir, "" + RESET)
                print(GRAS + "  Note de composition :", composition,"" + RESET)

                if moyenne_devoir > composition:
                    print(ROUX +"  Progression : vous avez chuté ; De", moyenne_devoir,
                          "aux devoirs à", composition, "à la composition" + RESET)
                elif composition > moyenne_devoir:
                    print(VERT +"  Progression : vous avez fait un progrès ; De", moyenne_devoir,
                          "aux devoirs à", composition, "à la composition" + RESET)
                else:
                    print(GRIS +"  Progression :  Votre niveau est resté stable entre les devoirs et la composition" + RESET)

                print(GRAS +"  Pondéré :", round(points, 2), "" + RESET)

    elif choix == "2":
        effacerEcran()
        
        print(GRAS + VIOLET +"\nMerci d'avoir utilisé l'application CalculArth." + RESET)





