from verificateur import analyser_composition, calculer_entropie, evaluer_robustesse, donner_conseils, est_mdp_courants, calculer_empreinte_sha1, separer_empreinte, compter_fuites
import pytest, hashlib, verificateur, requests
from app import app


def test_analyse_majuscules_et_chiffres():
    a = analyser_composition("ABC123")
    assert a == {"longueur": 6,  
                          "minuscules": False, 
                          "majuscules": True, 
                          "chiffres": True, 
                          "symboles": False}


def test_analyse_chaîne_vide():
    b = analyser_composition("")
    assert b == {"longueur": 0,  
                          "minuscules": False, 
                          "majuscules": False, 
                          "chiffres": False, 
                          "symboles": False}

def test_analyse_symboles():
    c = analyser_composition("()#*")
    assert c == {"longueur": 4,  
                              "minuscules": False, 
                              "majuscules": False, 
                              "chiffres": False, 
                              "symboles": True}

def test_entropie_symboles():
    analyse = analyser_composition("()#")
    assert calculer_entropie(analyse)== pytest.approx(15)

def test_entropie_minuscules():
    analyse = analyser_composition("abcdefgh")
    assert calculer_entropie(analyse)== pytest.approx(37.603517745128734)

def test_entropie_chaîne_vide():
    analyse = analyser_composition("")
    assert calculer_entropie(analyse)== pytest.approx(0)

def test_entropie_all():
    analyse = analyser_composition("Aa1#")
    assert calculer_entropie(analyse)== pytest.approx(26.21835540671055)


def test_robustesse_faible():
    seuils = 40
    assert evaluer_robustesse(seuils) == "Faible"


def test_robustesse_fort():
    seuils = 80
    assert evaluer_robustesse(seuils) == "Fort"

def test_robustesse_moyen():
    seuils = 50
    assert evaluer_robustesse(seuils) == "Moyen"

def test_robustesse_limite_60_bits():
    seuils = 60
    assert evaluer_robustesse(seuils) == "Moyen"


def test_conseils_mot_de_passe_complet():
    analyse = analyser_composition("1234@#Stv78")
    assert donner_conseils(analyse) == []

def test_conseils_chaîne_vide():
    analyse = analyser_composition("")
    assert len(donner_conseils(analyse)) == 5

def test_conseils_sans_symboles():
    analyse = analyser_composition("1234Attention")
    assert "Ajoutez des symboles" in donner_conseils(analyse)


def test_conseils_mot_de_passe_court():
    analyse = analyser_composition("1Ab#O")
    assert "Veuillez saisir un mot de passe plus long" in donner_conseils(analyse)

def test_conseil_longueur_limite_6():
    analyse = analyser_composition("2Bc#IH")
    assert "Veuillez saisir un mot de passe plus long" not in donner_conseils(analyse) 

def test_mdp_courants_detecte():
    assert est_mdp_courants("admin123")


def test_variante_majuscules_detectee():
    assert est_mdp_courants("motdepasse")


def test_variante_chiffres_en_fin_detectee():
    assert est_mdp_courants("qwerty123")


def test_variante_symboles_en_fin_detectee():
    assert est_mdp_courants("basket@")


def test_mdp_invente_non_detecte():
    assert not est_mdp_courants("Zq7!rLm2#vXe9@tPw4")


def test_chaine_vide_non_detectee():
    assert not est_mdp_courants("")


def test_empreinte_password():
    assert calculer_empreinte_sha1("password") == "5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8"


def test_empreinte_longueur():
    assert len(calculer_empreinte_sha1("...")) == 40


def test_empreinte_majuscules():
    empreinte = calculer_empreinte_sha1("password")
    assert empreinte == empreinte.upper()


def test_empreintes_differentes():
    assert calculer_empreinte_sha1("6EAE3A5B062C6D0D79F070C26E6D62486B40CB46") != calculer_empreinte_sha1("6EAE3A5B062C6D0D79F070C26E6D62")


def test_separer_empreinte():
    empreinte = calculer_empreinte_sha1("password")
    assert separer_empreinte(empreinte) == ("5BAA6","1E4C9B93F3F0682250B6CF8331B7EE68FD8")


REPONSE_SIMULEE = "AAAA1:3\nBBBB2:12\nCCCC3:1"


def test_suite_presente():
    assert compter_fuites("BBBB2", REPONSE_SIMULEE) == 12


def test_suite_absente():
    assert compter_fuites("ZZZZ9", REPONSE_SIMULEE) == 0


def test_reponse_vide():
    assert compter_fuites("AAAA1", "") == 0


def test_premiere_et_derniere_ligne():
    assert compter_fuites("AAAA1", REPONSE_SIMULEE) == 3
    assert compter_fuites("CCCC3", REPONSE_SIMULEE) == 1



SUITE = "1E4C9B93F3F0682250B6CF8331B7EE68FD8"
AUTRE = "0" * 35

def test_mot_de_passe_present(monkeypatch):
    def fausse_api(*args, **kwargs):
        return f"{AUTRE}:3\r\n{SUITE}:42"
    monkeypatch.setattr(verificateur, "recuperer_reponse_api", fausse_api)
    assert verificateur.verifier_fuites("password") == 42


def test_fuite_absente(monkeypatch):
    def fausse_api(*args, **kwargs):
        return f"{AUTRE}:3"
    monkeypatch.setattr(verificateur, "recuperer_reponse_api", fausse_api)
    assert verificateur.verifier_fuites("password") == 0

def test_panne_reseau(monkeypatch):
    def fausse_api(*args, **kwargs):
        raise requests.exceptions.ConnectionError()
    monkeypatch.setattr(verificateur, "recuperer_reponse_api", fausse_api)
    assert verificateur.verifier_fuites("password") is None

def test_analyser_mot_de_passe_renvoie_un_resultat(monkeypatch):
    monkeypatch.setattr(verificateur, "verifier_fuites", lambda mdp: 0)
    resultat = verificateur.analyser_mot_de_passe("azerty123")
    assert resultat["niveau"] == "Faible"
    assert resultat["nombre_fuites"] == 0


def test_champ_vide():
    reponse = app.test_client().post("/", data={"mdp": ""})
    assert reponse.status_code == 200
    assert "Saisis un mot de passe" in reponse.get_data(as_text=True)

def test_mot_de_passe_absent_de_la_page(monkeypatch):
    monkeypatch.setattr(verificateur, "verifier_fuites", lambda mdp: 0)
    reponse = app.test_client().post("/", data={"mdp": "Exemple-Invente-42"})
    assert reponse.status_code == 200
    assert "Exemple-Invente-42" not in reponse.get_data(as_text=True)