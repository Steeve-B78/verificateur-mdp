import string
import math
import pwinput
import hashlib
import requests
#print(string.ascii_lowercase)  # "abc"
#print(string.digits)           # "123"
#print(string.ascii_uppercase)  # "ABC"
#print(string.punctuation)      # "%&*()"




def analyser_composition(mdp):
    a_minuscule = False
    a_majuscule = False
    a_chiffre = False
    a_symbole = False
    

    for c in mdp:
        if c in string.ascii_lowercase:
            a_minuscule = True
        if c in string.ascii_uppercase:
                    a_majuscule = True
        if c in string.digits:
                    a_chiffre = True
        if c in string.punctuation:
                    a_symbole = True

    d ={"longueur": len(mdp),  
                          "minuscules": a_minuscule, 
                          "majuscules": a_majuscule, 
                          "chiffres": a_chiffre, 
                          "symboles": a_symbole}
    return d

def calculer_entropie(analyse):
        taille = 0
        if analyse["minuscules"] == True:
                taille +=26
        if analyse["majuscules"] == True:
                        taille +=26
        if analyse["chiffres"] == True:
                        taille +=10
        if analyse["symboles"] == True:
                        taille += 32     
        if taille == 0:
                return 0 
        return analyse["longueur"]*math.log2(taille)


def donner_conseils(analyse):
        conseils = []
        if not analyse["minuscules"]:
                conseils.append("Ajoutez des lettres minuscules")
        if not analyse["majuscules"]:
                conseils.append("Ajoutez des lettres majuscules")
        if not analyse["chiffres"]:
                conseils.append("Ajoutez des chiffres")
        if not analyse["symboles"]:
                conseils.append("Ajoutez des symboles")
        if analyse["longueur"] < 6:
                conseils.append("Veuillez saisir un mot de passe plus long")
        return conseils
        
def evaluer_robustesse(bits):
        if bits > 60:
                return "Fort"  
        elif bits > 40 and bits <= 60:
                return "Moyen"     
        else:
                return "Faible"

def est_mdp_courants(mdp):
        with open("mots_de_passe_courants.txt","r", encoding='utf-8') as f:
                mots_courants = {ligne.strip() for ligne in f}
        caracteres_a_retirer = string.digits + string.punctuation
        minuscules = mdp.lower()
        sans_fin = minuscules.rstrip(caracteres_a_retirer)
        candidats = [mdp, minuscules, sans_fin]
        for candidat in candidats :
                if candidat in mots_courants and candidat != "":
                        return True        
        return False

def calculer_empreinte_sha1(mdp):
        octets = mdp.encode("utf-8")
        empreinte = hashlib.sha1(octets)
        return empreinte.hexdigest().upper()

def separer_empreinte(empreinte):
        debut = empreinte[:5]
        fin = empreinte[5:]
        return debut , fin


def recuperer_reponse_api(debut, timeout=5):
        if len(debut) != 5:
                raise ValueError("Le début de l'empreinte doit faire 5 caractères")
        adresse = f"https://api.pwnedpasswords.com/range/{debut}"
        reponse = requests.get(adresse, timeout=timeout)
        reponse.raise_for_status()
        return reponse.text

def compter_fuites(suite, reponse):
    for ligne in reponse.splitlines():
        candidat, nombre = ligne.split(":")
        if candidat == suite:
            return int(nombre)
    return 0

def verifier_fuites(mdp, timeout=5):
    empreinte = calculer_empreinte_sha1(mdp)
    debut, suite = separer_empreinte(empreinte)
    try:
        reponse = recuperer_reponse_api(debut, timeout)
    except requests.exceptions.RequestException:
        return None
    return compter_fuites(suite, reponse)


def analyser_mot_de_passe(mot_de_passe):
        analyse = analyser_composition(mot_de_passe)
        bits = calculer_entropie(analyse)
        conseils = donner_conseils(analyse)
        niveau = evaluer_robustesse(bits)
        est_courants = est_mdp_courants(mot_de_passe)
        nombre_fuites = verifier_fuites(mot_de_passe)
        if est_courants:
                niveau = "Faible"
                conseils.append("Ce mot de passe figure parmi les plus courants : changez-le.")
        if nombre_fuites is not None and nombre_fuites > 0:
                niveau = "Faible"
                conseils.append("Ce mot de passe est apparu dans des fuites de données : changez-le.")
        return {
                "analyse": analyse,
                "bits": bits,
                "niveau": niveau,
                "conseils": conseils,
                "nombre_fuites": nombre_fuites,
        }


                
if __name__ == "__main__":               
        mot_de_passe = pwinput.pwinput("Saisissez votre mot de passe : ")
        resultat = analyser_mot_de_passe(mot_de_passe)
        analyse = resultat["analyse"]
        bits = resultat["bits"]
        niveau = resultat["niveau"]
        conseils = resultat["conseils"]
        nombre_fuites = resultat["nombre_fuites"]

        print(f"Longueur : {analyse['longueur']}")
        print(f"Minuscules : {'oui' if analyse['minuscules'] else 'non'}")
        print(f"Majuscules : {'oui' if analyse['majuscules'] else 'non'}")
        print(f"Chiffres : {'oui' if analyse['chiffres'] else 'non'}")
        print(f"Symboles : {'oui' if analyse['symboles'] else 'non'}")
        print(f"Entropie : {bits:.1f} bits")
        print(f"Niveau : {niveau}")

        if nombre_fuites is None:
                print("Vérification en ligne impossible")
        elif nombre_fuites == 0:
                print("Aucune fuite connue")
        else:
              print(f"Trouvé dans des fuites : {nombre_fuites} fois")
  

        if conseils:
                print("Conseils pour l'améliorer :")
                for conseil in conseils:
                        print(f"- {conseil}")




        
        
           






        

        











