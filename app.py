import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from io import BytesIO

# ============================================
# 1. CONFIGURATION DE LA PAGE
# ============================================
st.set_page_config(page_title="Traducteur AI", page_icon="")

# --- Fond dégradé personnalisé ---
# On injecte du CSS dans la page via st.markdown().
# unsafe_allow_html=True est nécessaire car Streamlit, par sécurité,
# n'interprète pas le HTML/CSS par défaut (pour éviter les failles XSS).
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e57c2 100%);
    }
    /* On ajuste le texte pour qu'il reste lisible sur fond foncé */
    h1, h2, h3, p, label, .stMarkdown {
        color: #f5f5f5 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Translate Your Text")
st.write("Enter a text, choose the languages, and get the translation.")

# ============================================
# 2. RÉCUPÉRER LA LISTE DES LANGUES DISPONIBLES
# ============================================
# get_supported_languages() renvoie un dictionnaire {"nom": "code"}
# Exemple : {"french": "fr", "english": "en", ...}
langues_dict = GoogleTranslator().get_supported_languages(as_dict=True)
noms_langues = list(langues_dict.keys())  # ["french", "english", ...]

# ============================================
# 3. INTERFACE : zone de texte + sélecteurs de langue
# ============================================
texte_utilisateur = st.text_area("Text to translate:", height=150)

col1, col2 = st.columns(2)  # deux colonnes côte à côte
with col1:
    langue_source = st.selectbox("Source language", noms_langues, index=noms_langues.index("french"))
with col2:
    langue_cible = st.selectbox("Target language", noms_langues, index=noms_langues.index("english"))

# ============================================
# 4. BOUTON DE TRADUCTION + LOGIQUE
# ============================================
if st.button("Translate 🔁"):
    if texte_utilisateur.strip() == "":
        st.warning("Please enter a text before translating.")
    else:
        # On récupère les codes correspondant aux noms choisis (ex: "french" -> "fr")
        code_source = langues_dict[langue_source]
        code_cible = langues_dict[langue_cible]

        try:
            traducteur = GoogleTranslator(source=code_source, target=code_cible)
            resultat = traducteur.translate(texte_utilisateur)

            st.subheader("Result:")

            # st.code() affiche un cadre avec une icône de copie automatique au survol
            st.code(resultat, language=None)

            # --- Text-to-speech ---
            # gTTS a besoin d'un code langue court (ex: "en", "fr") : on le récupère
            # à partir du code_cible, en ne gardant que les 2 premières lettres
            # car certains codes deep-translator ont un format légèrement différent.
            try:
                audio_stream = BytesIO()  # fichier audio "en mémoire", pas sur le disque
                tts = gTTS(text=resultat, lang=code_cible)
                tts.write_to_fp(audio_stream)  # on écrit l'audio généré dans ce fichier mémoire
                audio_stream.seek(0)  # on remet le curseur au début pour pouvoir le lire

                st.audio(audio_stream, format="audio/mp3")
            except Exception:
                st.info("🔇 Audio playback is not available for this language.")

        except Exception as e:
            st.error(f"An error occurred: {e}")
