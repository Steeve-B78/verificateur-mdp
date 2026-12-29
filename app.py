from flask import Flask, render_template, request
from verificateur import analyser_mot_de_passe



app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def accueil():
    resultat = None
    if request.method == "POST":
        mdp = request.form.get("mdp", "")
        if mdp == "":
            resultat = "Saisis un mot de passe."
        else:
            # Provisoire : à remplacer par ta logique de C2
            resultat = f"Mot de passe reçu : {len(mdp)} caractères."
    return render_template("index.html", resultat=resultat)

if __name__ == "__main__":
    app.run()

