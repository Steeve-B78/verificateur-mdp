from flask import Flask, render_template, request
from verificateur import analyser_mot_de_passe

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def accueil():
    resultat = None
    erreur = None
    if request.method == "POST":
        mdp = request.form.get("mdp", "")
        if mdp == "":
            erreur = "Saisis un mot de passe."
        else:
            resultat = analyser_mot_de_passe(mdp)
    return render_template("index.html", resultat=resultat, erreur=erreur)

if __name__ == "__main__":
    app.run()

