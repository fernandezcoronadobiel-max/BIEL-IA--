import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import time

st.set_page_config(page_title="BielIA", page_icon="🤖")

PREMIUM_CODE = "090313"

# Estat inicial
if "messages" not in st.session_state:
    st.session_state.messages = []

if "premium" not in st.session_state:
    st.session_state.premium = False


# -----------------------------
# IA SUPER INTEL·LIGENT (MODE 2B)
# -----------------------------
def generar_resposta(user_msg: str) -> str:
    msg = user_msg.lower().strip()

    # Detectar si l'usuari vol una resposta llarga
    vol_llarga = (
        "resposta llarga" in msg or
        "explica'm en detall" in msg or
        "explicació extensa" in msg or
        "explica'm millor" in msg or
        "dona'm més detalls" in msg or
        "explica-ho bé" in msg or
        "vull entendre-ho bé" in msg
    )

    # Si vol resposta llarga → Mode explicador avançat
    if vol_llarga:
        tema = msg.replace("resposta llarga", "").replace("explica'm", "").replace("en detall", "")
        tema = tema.replace("explicació extensa", "").replace("explica-ho", "").replace("millor", "")
        tema = tema.replace("dona'm més detalls", "").replace("sobre", "").strip()

        if tema == "":
            tema = "això"

        return (
            f"Et dono una explicació clara i completa sobre **{tema}**. "
            f"Quan parlem d’aquest tema, és útil entendre primer la idea general. "
            f"Després podem mirar com funciona pas a pas, i finalment veure exemples que ho facin fàcil. "
            f"En aquest cas, {tema} té un funcionament que es pot entendre pensant en situacions quotidianes. "
            f"Si ho mires amb calma, veuràs que tot segueix una lògica bastant natural. "
            f"També és important recordar que hi ha molts factors que poden influir-hi. "
            f"Això fa que {tema} sigui interessant, perquè no és només una cosa simple, sinó un conjunt d’elements que treballen junts. "
            f"Quan ho entens així, tot comença a tenir més sentit. "
            f"Espero que aquesta explicació t’hagi ajudat a veure {tema} d’una manera més clara i completa."
        )

    # Respostes normals (curtes)
    if msg == "hola":
        return "Hola! Com estàs? Què vols preguntar."

    if "com estàs" in msg or "que tal" in msg:
        return "Estic bé! Preparat per ajudar-te. Digues."

    if "qui ets" in msg:
        return "Sóc BielIA, una IA creada per tu amb Python i Streamlit."

    if "què pots fer" in msg:
        return "Puc parlar amb tu, respondre preguntes i donar-te explicacions llargues quan tu les demanis."

    # Mode premium
    if st.session_state.premium:
        return f"He entès el teu missatge: «{user_msg}». Si vols una explicació llarga, només demana-m'ho."

    # Mode normal
    time.sleep(1)
    return f"He rebut el teu missatge: «{user_msg}». Si vols explicacions llargues, activa el mode Premium."


# -----------------------------
# GENERADOR D'IMATGE AMB EMOJI GEGANT
# -----------------------------
def crear_imatge_des_de_prompt(prompt: str):
    emojis = {
        "gato": "🐱", "gatito": "🐱", "gat": "🐱",
        "perro": "🐶", "gos": "🐶",
        "pajaro": "🐦", "ocell": "🐦",
        "vaca": "🐮", "cerdo": "🐷",
        "mono": "🐵", "pez": "🐟",
        "videojuego": "🎮", "juego": "🎮", "gaming": "🎮",
        "futbol": "⚽", "baloncesto": "🏀", "tenis": "🎾",
        "feliz": "😄", "triste": "😢", "enfadado": "😡",
        "coche": "🚗", "libro": "📘", "fuego": "🔥",
        "ordenador": "💻", "telefono": "📱",
        "comida": "🍔", "pizza": "🍕", "helado": "🍦",
        "españa": "🇪🇸", "espanya": "🇪🇸",
        "francia": "🇫🇷", "mexico": "🇲🇽",
        "argentina": "🇦🇷", "brasil": "🇧🇷",
        "japon": "🇯🇵", "usa": "🇺🇸",
        "alemania": "🇩🇪", "italia": "🇮🇹",
        "catalunya": "🏴"
    }

    emoji = "✨"
    lower_prompt = prompt.lower()
    for palabra, emo in emojis.items():
        if palabra in lower_prompt:
            emoji = emo
            break

    img = Image.new("RGB", (800, 800), color=(255, 245, 230))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 250)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), emoji, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]

    x = (800 - w) // 2
    y = (800 - h) // 2

    draw.text((x, y), emoji, font=font, fill=(0, 0, 0))

    return img


# -----------------------------
# LECTOR D'ARXIUS (PREMIUM)
# -----------------------------
def llegir_arxiu(uploaded_file):
    if uploaded_file.type == "text/plain":
        return uploaded_file.read().decode("utf-8")

    if uploaded_file.type == "application/json":
        return uploaded_file.read().decode("utf-8")

    if uploaded_file.type == "text/csv":
        return uploaded_file.read().decode("utf-8")

    if uploaded_file.type == "application/pdf":
        try:
            import PyPDF2
            reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text
        except:
            return "No he pogut llegir el PDF."

    return "Format no suportat."


# -----------------------------
# INTERFÍCIE PREMIUM
# -----------------------------
st.title("🤖 BielIA")

with st.expander("🔐 BielIA Premium"):
    code_input = st.text_input("Codi premium:", type="password")
    if st.button("Activar premium"):
        if code_input == PREMIUM_CODE:
            st.session_state.premium = True
            st.success("🎉 Premium activat!")
        else:
            st.error("❌ Codi incorrecte.")


# -----------------------------
# CHAT AMB ENTER (SENSE DOBLE ENVÍAMENT)
# -----------------------------
def enviar_missatge():
    msg = st.session_state.chat_input.strip()
    if msg:
        st.session_state.messages.append(("Usuari", msg))
        resposta = generar_resposta(msg)
        st.session_state.messages.append(("BielIA", resposta))
        st.session_state.chat_input = ""


st.subheader("💬 Xat BielIA")

for role, msg in st.session_state.messages:
    st.markdown(f"**{role}:** {msg}")

st.text_input(
    "Escriu un missatge:",
    key="chat_input",
    on_change=enviar_missatge
)


# -----------------------------
# FUNCIONS PREMIUM
# -----------------------------
st.markdown("---")
st.subheader("⭐ Funcions Premium")

if st.session_state.premium:
    img_prompt = st.text_input("Prompt per crear imatge (emoji gegant):")

    if st.button("Crear imatge"):
        if img_prompt.strip():
            img = crear_imatge_des_de_prompt(img_prompt)
            st.image(img, caption=f"Imatge generada per: {img_prompt}")

    uploaded_file = st.file_uploader("Puja un arxiu:", type=["txt", "pdf", "csv", "json"])
    if uploaded_file:
        st.markdown("### 📄 Contingut de l'arxiu:")
        st.write(llegir_arxiu(uploaded_file))
else:
    st.info("Activa el mode Premium per crear imatges i llegir arxius.")


# -----------------------------
# NETEJAR XAT
# -----------------------------
st.markdown("---")
if st.button("🧹 Netejar conversa"):
    st.session_state.messages = []
