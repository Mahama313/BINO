#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier

# =========================================
# CONFIGURATION PAGE
# =========================================

st.set_page_config(
    page_title="AI Learning Lab",
    page_icon="🚀",
    layout="wide"
)

# =========================================
# CSS PERSONNALISÉ
# =========================================

st.markdown("""
<style>

.main-title {
    font-size: 3rem;
    color: #1f77b4;
    text-align: center;
    font-weight: bold;
    margin-bottom: 20px;
}

.card {
    background-color: #f0f2f6;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
}

.success-box {
    background-color: #e8f5e9;
    padding: 15px;
    border-radius: 10px;
    border-left: 5px solid green;
}

.info-box {
    background-color: #e3f2fd;
    padding: 15px;
    border-radius: 10px;
    border-left: 5px solid blue;
}

.quiz-box {
    background-color: #fff3e0;
    padding: 15px;
    border-radius: 10px;
    border-left: 5px solid orange;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# TITRE PRINCIPAL
# =========================================

st.markdown(
    "<div class='main-title'>🚀 AI Learning Lab</div>",
    unsafe_allow_html=True
)

st.write("Apprends Python, Data Science et Machine Learning facilement.")

# =========================================
# SIDEBAR
# =========================================

menu = st.sidebar.selectbox(
    "📚 Choisir un module",
    [
        "Accueil",
        "Python",
        "Numpy",
        "Pandas",
        "Visualisation",
        "Machine Learning",
        "Quiz Final"
    ]
)

# =========================================
# ACCUEIL
# =========================================

if menu == "Accueil":

    st.markdown("""
    <div class='info-box'>
    Bienvenue dans la plateforme d'apprentissage IA.
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Modules", "6")

    with col2:
        st.metric("Quiz", "10")

    with col3:
        st.metric("Niveau", "Débutant")

    st.image(
        "https://images.unsplash.com/photo-1516321318423-f06f85e504b3",
        use_container_width=True
    )

# =========================================
# PYTHON
# =========================================

elif menu == "Python":

    st.header("🐍 Introduction à Python")

    st.write("""
    Une variable permet de stocker une valeur.
    """)

    code = """
x = 10
y = 5

print(x + y)
"""

    st.code(code, language="python")

    st.subheader("🧪 Teste toi-même")

    number1 = st.number_input("Nombre 1", value=0)
    number2 = st.number_input("Nombre 2", value=0)

    if st.button("Additionner"):
        st.success(f"Résultat = {number1 + number2}")

# =========================================
# NUMPY
# =========================================

elif menu == "Numpy":

    st.header("🔢 Introduction à NumPy")

    st.write("""
    NumPy permet de manipuler des tableaux numériques.
    """)

    array = np.array([1, 2, 3, 4, 5])

    st.write("Tableau NumPy :")
    st.write(array)

    st.write("Multiplication par 2 :")
    st.write(array * 2)

    st.code("""
import numpy as np

array = np.array([1,2,3])
print(array * 2)
""", language="python")

# =========================================
# PANDAS
# =========================================

elif menu == "Pandas":

    st.header("📊 Introduction à Pandas")

    data = {
        "Nom": ["Ali", "Jean", "Sara"],
        "Age": [20, 25, 22]
    }

    df = pd.DataFrame(data)

    st.write("DataFrame :")
    st.dataframe(df)

    st.code("""
import pandas as pd

df = pd.DataFrame(data)
print(df)
""", language="python")

# =========================================
# VISUALISATION
# =========================================

elif menu == "Visualisation":

    st.header("📈 Visualisation de données")

    x = np.linspace(0, 10, 100)
    y = np.sin(x)

    fig, ax = plt.subplots()

    ax.plot(x, y)

    ax.set_title("Courbe Sinus")

    st.pyplot(fig)

    st.code("""
x = np.linspace(0,10,100)
y = np.sin(x)

plt.plot(x,y)
plt.show()
""", language="python")

# =========================================
# MACHINE LEARNING
# =========================================

elif menu == "Machine Learning":

    st.header("🤖 Machine Learning")

    st.write("""
    Exemple simple de classification avec Decision Tree.
    """)

    iris = load_iris()

    X = iris.data
    y = iris.target

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = DecisionTreeClassifier()

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    st.metric("Accuracy", f"{accuracy:.2f}")

    st.success("Le modèle a appris à reconnaître les fleurs.")

    st.code("""
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier()

model.fit(X_train, y_train)
""", language="python")

# =========================================
# QUIZ FINAL
# =========================================

elif menu == "Quiz Final":

    st.header("🎯 Quiz Final")

    score = 0

    st.markdown("""
    <div class='quiz-box'>
    Réponds aux questions suivantes.
    </div>
    """, unsafe_allow_html=True)

    q1 = st.radio(
        "1. Que fait print() ?",
        [
            "Afficher du texte",
            "Créer une boucle",
            "Supprimer une variable"
        ]
    )

    if q1 == "Afficher du texte":
        score += 1

    q2 = st.radio(
        "2. Pandas sert à :",
        [
            "Créer des jeux",
            "Manipuler des données",
            "Créer des vidéos"
        ]
    )

    if q2 == "Manipuler des données":
        score += 1

    q3 = st.radio(
        "3. NumPy sert principalement à :",
        [
            "Manipuler des tableaux numériques",
            "Créer des sites web",
            "Faire des emails"
        ]
    )

    if q3 == "Manipuler des tableaux numériques":
        score += 1

    if st.button("Voir mon score"):

        st.subheader(f"✅ Score : {score}/3")

        if score == 3:

            st.markdown("""
            <div class='success-box'>
            Excellent travail 🎉
            </div>
            """, unsafe_allow_html=True)

        elif score == 2:

            st.warning("Très bien 👍")

        else:

            st.error("Continue à apprendre 📚")

# =========================================
# FOOTER
# =========================================

st.sidebar.markdown("---")
st.sidebar.info("Développé avec Streamlit 🚀")

