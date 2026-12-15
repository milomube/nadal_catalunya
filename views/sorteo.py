import streamlit as st
import random
import time
import json
import base64

from pathlib import Path
from html import escape


# -------------------------------
# RUTAS DE LOS ARCHIVOS
# -------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
ASSETS_DIR = BASE_DIR / "assets"
RESOURCES_DIR = BASE_DIR / "resources"

TIO_GIF = ASSETS_DIR / "caga_tio.gif"
SANTA_GIF = ASSETS_DIR / "santa.gif"
REYES_GIF = ASSETS_DIR / "reyes.gif"
BG_IMG = ASSETS_DIR / "banner.avif"

PARTICIPANTES = RESOURCES_DIR / "participantes.json"


# -------------------------------
# CARGAR RECURSOS
# -------------------------------

def file_to_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


tio_b64 = file_to_base64(TIO_GIF)
santa_b64 = file_to_base64(SANTA_GIF)
reyes_b64 = file_to_base64(REYES_GIF)
bg_b64 = file_to_base64(BG_IMG)


# -------------------------------
# CARGAR PARTICIPANTES
# -------------------------------

grupos = {}

if PARTICIPANTES.exists():
    try:
        contenido = PARTICIPANTES.read_text(
            encoding="utf-8-sig"
        ).strip()

        if contenido:
            grupos = json.loads(contenido)

            if not isinstance(grupos, dict):
                grupos = {}
                st.error("El formato del archivo JSON no es válido.")

    except json.JSONDecodeError:
        st.error("El archivo de participantes contiene un JSON incorrecto.")

    except OSError:
        st.error("No se ha podido leer el archivo de participantes.")


# -------------------------------
# ESTADO DEL SORTEO
# -------------------------------

if "ganadores" not in st.session_state:
    st.session_state.ganadores = []


# -------------------------------
# FONDO DE LA APLICACIÓN
# -------------------------------

st.markdown(f"""
<style>

[data-testid="stAppViewContainer"] {{
    background-image: url("data:image/avif;base64,{bg_b64}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}

[data-testid="stHeader"] {{
    background: transparent;
}}

[data-testid="stSidebar"] {{
    display: none;
}}

[data-testid="stSidebarCollapsedControl"] {{
    display: none;
}}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# ESTILOS NAVIDEÑOS
# -------------------------------

st.markdown("""
<style>

.block-container {
    padding-top: 1rem;
    padding-bottom: 1rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

.title {
    text-align: center;
    font-size: 52px;
    font-weight: 800;
    color: white;
}

.subtitle {
    text-align: center;
    font-size: 22px;
    color: #e0f2eb;
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    font-size: 30px;
    min-height: 300px;

    display: flex;
    flex-direction: column;
    justify-content: center;

    box-shadow: 0px 4px 15px rgba(0,0,0,0.25);
    animation: fadeIn 0.8s ease-in;

    color: black !important;
}

.card strong {
    color: black !important;
}

.group-members {
    font-size: 16px;
    font-weight: 400;
    line-height: 1.4;
    margin-top: 8px;
}

.rank3 {
    border-top: 10px solid #c0392b;
}

.rank2 {
    border-top: 10px solid #27ae60;
}

.rank1 {
    border-top: 10px solid #f1c40f;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: scale(0.9);
    }

    to {
        opacity: 1;
        transform: scale(1);
    }
}

h3 {
    color: white !important;
}

[data-testid="stAppViewContainer"] p {
    color: white;
}


/* BOTONES */

div.stButton > button {
    background-color: #c62828;
    color: white;
    border: 3px solid white;
    border-radius: 12px;
    font-size: 20px;
    font-weight: 700;
    padding: 0.6em 1.5em;
    transition: all 0.25s ease;
}

div.stButton > button:hover {
    background-color: #b71c1c;
    border-color: white;
    transform: scale(1.03);
}

div.stButton > button:active {
    transform: scale(0.98);
}

div.stButton > button:disabled {
    opacity: 0.6;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# TÍTULO
# -------------------------------

st.markdown("""
<div class="title">
    🎄 Sorteo Navideño 🎄
</div>

<div class="subtitle">
    IT Academy · Data Analytics
</div>
""", unsafe_allow_html=True)


# -------------------------------
# PERSONAJES ANIMADOS
# -------------------------------

st.markdown(f"""
<style>

.floating-zone {{
    position: relative;
    width: 100%;
    height: 130px;
    overflow: hidden;
    margin-top: 25px;
    margin-bottom: 5px;
}}

.character {{
    position: absolute;
    bottom: 0;
    height: 130px;
}}

.left-to-right {{
    left: -150px;
    animation: moveLTR 14s linear infinite;
}}

.right-to-left {{
    left: 110%;
    animation: moveRTL 16s linear infinite;
}}

@keyframes moveLTR {{
    0% {{ left: -150px; }}
    100% {{ left: 110%; }}
}}

@keyframes moveRTL {{
    0% {{ left: 110%; }}
    100% {{ left: -150px; }}
}}

</style>

<div class="floating-zone">
    <img
        src="data:image/gif;base64,{tio_b64}"
        class="character left-to-right"
    >
    <img
        src="data:image/gif;base64,{santa_b64}"
        class="character right-to-left"
        style="animation-delay:3s;"
    >
    <img
        src="data:image/gif;base64,{reyes_b64}"
        class="character left-to-right"
        style="animation-delay:6s;"
    >
</div>
""", unsafe_allow_html=True)


# -------------------------------
# GRUPOS PARTICIPANTES
# -------------------------------

if not grupos:

    st.info("🎄 Estamos esperando la llegada de los grupos participantes. "
            "¡El sorteo comenzará muy pronto!")

    st.stop()

st.subheader("👥 Grupos Participantes")

st.write(", ".join(grupos.keys()))


# -------------------------------
# FUNCIONES DEL SORTEO
# -------------------------------

def realizar_sorteo():
    st.session_state.ganadores = random.sample(
        list(grupos.items()),
        3
    )

    st.session_state.animar_sorteo = True


def reiniciar_sorteo():
    st.session_state.ganadores = []
    st.session_state.animar_sorteo = False


def mostrar_tarjeta(posicion, nombre, miembros):

    miembros_html = "<br>".join(
        escape(str(miembro)) for miembro in miembros
    )

    return (
        f'<div class="card rank{posicion}">'
        f'<div class="group-title">'
        f'📊 Grupo {posicion}: {escape(nombre)}'
        f'</div>'
        f'<div class="group-members">'
        f'{miembros_html}'
        f'</div>'
        f'</div>'
    )


# -------------------------------
# BOTONES
# -------------------------------

if len(grupos) < 3:
    st.error("Se necesitan al menos tres grupos.")
    st.stop()


if not st.session_state.ganadores:

    st.button(
        "❄️ SORTEAR",
        use_container_width=True,
        on_click=realizar_sorteo
    )

else:

    st.button(
        "🔄 REINICIAR SORTEO",
        use_container_width=True,
        on_click=reiniciar_sorteo
    )


# -------------------------------
# RESULTADOS DEL SORTEO
# -------------------------------

if st.session_state.ganadores:

    st.subheader("🎅 Resultados del sorteo")

    ganadores = st.session_state.ganadores

    animar = st.session_state.get(
        "animar_sorteo",
        False
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        tarjeta1 = st.empty()

    with col2:
        tarjeta2 = st.empty()

    with col3:
        tarjeta3 = st.empty()

    # Grupo 3
    if animar:
        time.sleep(1)

    tarjeta3.markdown(
        mostrar_tarjeta(3, *ganadores[2]),
        unsafe_allow_html=True
    )

    # Grupo 2
    if animar:
        time.sleep(1.5)

    tarjeta2.markdown(
        mostrar_tarjeta(2, *ganadores[1]),
        unsafe_allow_html=True
    )

    # Grupo 1
    if animar:
        time.sleep(2)

    tarjeta1.markdown(
        mostrar_tarjeta(1, *ganadores[0]),
        unsafe_allow_html=True
    )

    st.session_state.animar_sorteo = False