# CodeAlpha - Language Translation Tool

Application web de traduction de texte, réalisée dans le cadre du stage **Artificial Intelligence Internship** chez **CodeAlpha**.

## Description

Cette application permet de :
- Saisir un texte dans une langue source
- Choisir la langue source et la langue cible parmi toutes les langues supportées
- Obtenir la traduction instantanément
- Écouter la traduction grâce à la synthèse vocale (text-to-speech)

## Technologies utilisées

- [Streamlit](https://streamlit.io/) — interface web interactive
- [deep-translator](https://pypi.org/project/deep-translator/) — moteur de traduction (Google Translate)
- [gTTS](https://pypi.org/project/gTTS/) — synthèse vocale (Google Text-to-Speech)

## Installation

```bash
git clone https://github.com/<votre-utilisateur>/CodeAlpha_LanguageTranslationTool.git
cd CodeAlpha_LanguageTranslationTool
pip install -r requirements.txt
```

## Utilisation

```bash
streamlit run app.py
```

L'application s'ouvre automatiquement dans le navigateur à l'adresse `http://localhost:8501`.

## Structure du projet

```
CodeAlpha_LanguageTranslationTool/
├── app.py              # Application Streamlit principale
├── app.ipynb           # Notebook de développement / exploration
├── requirements.txt    # Dépendances Python
└── README.md
```

## Aperçu

1. L'utilisateur entre un texte
2. Il sélectionne la langue source et la langue cible
3. Il clique sur "Translate"
4. Le résultat s'affiche, avec un bouton audio pour l'écouter

## Auteur

Projet réalisé par Malakou dans le cadre du stage CodeAlpha (Task 1 - Language Translation Tool).
