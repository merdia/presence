from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Charger le modèle
modele = joblib.load("modele.pkl")


# =========================
# PAGE D'ACCUEIL
# =========================
@app.route("/")
def accueil():
    return render_template("accueil.html")


# =========================
# PAGE DE PRÉDICTION
# =========================
@app.route("/prediction")
def page_prediction():
    return render_template("index.html")


# =========================
# FAIRE LA PRÉDICTION
# =========================
@app.route("/predict", methods=["POST"])
def predict():

    tension = float(request.form["tension"])
    courant = float(request.form["courant"])
    puissance = float(request.form["puissance"])
    moyenne_tension = float(request.form["moyenne_tension"])
    delta_courant = float(request.form["delta_courant"])

    # Calcul des variables supplémentaires
    variation_tension = tension - moyenne_tension

    if courant != 0:
        ratio_puissance_courant = puissance / courant
    else:
        ratio_puissance_courant = 0

    # Préparer les données
    nouvelle_mesure = pd.DataFrame([[
        tension,
        courant,
        puissance,
        moyenne_tension,
        delta_courant,
        variation_tension,
        ratio_puissance_courant
    ]], columns=[
        "tension",
        "courant",
        "puissance_apparente_va",
        "moyenne_mobile_tension",
        "delta_courant",
        "variation_tension",
        "ratio_puissance_courant"
    ])

    # Prédiction
    prediction = modele.predict(nouvelle_mesure)

    if prediction[0] == 1:
        resultat = "⚠️ RISQUE DE PANNE"
    else:
        resultat = "✅ FONCTIONNEMENT NORMAL"

    return render_template(
        "index.html",
        prediction=resultat
    )


# =========================
# LANCER L'APPLICATION
# =========================
if __name__ == "__main__":
    app.run(debug=True)