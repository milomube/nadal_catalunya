import streamlit as st

st.set_page_config(
    page_title="Reto Navideño | IT Academy",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

paginas = [
    st.Page(
        "views/reto.py",
        title="Reto navideño",
        icon="🎄",
        default=True
    ),
    st.Page(
        "views/sorteo.py",
        title="Sorteo",
        icon="🎅"
    )
]

navegacion = st.navigation(
    paginas,
    position="top"
)

navegacion.run()