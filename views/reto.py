import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

# Recursos predeterminados
ruta_imagen = BASE_DIR / "assets" / "infografia.png"
ruta_zip = BASE_DIR / "resources" / "reto_navidad.zip"

# Cabecera
st.title("🎄 Reto Navideño")
st.markdown("### IT Academy · Data Analytics")

# Infografía

if ruta_imagen.exists():
    st.image(
        str(ruta_imagen),
        use_container_width=True
    )

else:
    st.info("Todavía no hay una infografía disponible.")

# Descarga de materiales
if ruta_zip.exists():

    st.download_button(
        label="🎁 Descargar materiales del reto",
        data=ruta_zip.read_bytes(),
        file_name="reto_navidad.zip",
        mime="application/zip",
        use_container_width=True
    )

else:
    st.info("Todavía no hay materiales disponibles.")