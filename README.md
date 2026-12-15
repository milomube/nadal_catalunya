# 🎄 Reto Navideño | IT Academy

Aplicación web desarrollada con Python y Streamlit para presentar el reto navideño de Data Analytics de IT Academy, compartir los materiales de la actividad y realizar un sorteo aleatorio entre los grupos participantes.

## Funcionalidades

### 🎁 Reto navideño
- Visualización de la infografía con las instrucciones del reto.
- Descarga de los materiales de la actividad en formato ZIP.

### 🎅 Sorteo
- Carga automática de los grupos e integrantes desde un archivo JSON.
- Selección aleatoria de tres grupos diferentes, sin reemplazo.
- Presentación progresiva de los resultados, del tercer al primer grupo.
- Fondo navideño y GIF animados del Caga Tió, Santa Claus y los Reyes Magos.
- Conservación de los resultados durante la sesión y posibilidad de reiniciar el sorteo.

## Estructura del proyecto

```text
.
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── .streamlit/
│   └── config.toml
├── views/
│   ├── reto.py
│   └── sorteo.py
├── assets/
│   ├── banner.avif
│   ├── caga_tio.gif
│   ├── santa.gif
│   ├── reyes.gif
│   └── infografia.jpg
└── resources/
    ├── participantes.json
    └── reto_navidad.zip
```

## Instalación y ejecución local

Clona el repositorio y accede al directorio del proyecto. Se recomienda utilizar un entorno virtual independiente. En Windows, si el proyecto está sincronizado con OneDrive, es preferible crear el entorno virtual fuera de esa carpeta.

**Windows (PowerShell):**

```powershell
python -m venv "$env:USERPROFILE\venvs\sorteo"
& "$env:USERPROFILE\venvs\sorteo\Scripts\Activate.ps1"
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instala las dependencias y ejecuta la aplicación desde la raíz del proyecto:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

La aplicación se abrirá en el navegador, normalmente en `http://localhost:8501`.

## Configuración de los participantes

El archivo `resources/participantes.json` contiene un diccionario en el que cada clave representa el nombre de un grupo y cada valor contiene la lista de sus integrantes.

Ejemplo con datos ficticios:

```json
{
    "Grupo A": ["Participante 1", "Participante 2"],
    "Grupo B": ["Participante 3", "Participante 4"],
    "Grupo C": ["Participante 5", "Participante 6"]
}
```

Para realizar el sorteo deben existir al menos tres grupos. El archivo debe guardarse con codificación UTF-8.

## Actualización de los materiales

| Archivo | Descripción |
| --- | --- |
| `assets/infografia.jpg` | Infografía con las instrucciones del reto. |
| `resources/reto_navidad.zip` | Materiales descargables de la actividad. |
| `assets/banner.avif` | Imagen de fondo del sorteo. |
| `assets/*.gif` | Personajes navideños animados. |
| `resources/participantes.json` | Grupos e integrantes del sorteo. |

Puedes sustituir estos archivos manteniendo sus nombres y ubicaciones, sin modificar el código de la aplicación. En Linux, los nombres distinguen entre mayúsculas y minúsculas.

## Despliegue en Streamlit Community Cloud

1. Sube el proyecto a un repositorio de GitHub, incluyendo `requirements.txt` y los recursos necesarios.
2. Accede a [Streamlit Community Cloud](https://share.streamlit.io/) e inicia sesión.
3. Crea una aplicación y selecciona el repositorio correspondiente.
4. Selecciona la rama `main` y establece `app.py` como archivo principal.
5. Selecciona una versión de Python compatible, preferiblemente la utilizada en las pruebas locales.
6. Pulsa **Deploy**.

No es necesario subir el entorno virtual: Streamlit instala las dependencias indicadas en `requirements.txt`.

## Tecnologías

- **Python**: lógica de negocio, lectura de JSON y selección aleatoria.
- **Streamlit**: interfaz web, navegación, descarga de archivos y gestión del estado de la sesión.
- **HTML y CSS**: diseño visual, tarjetas de resultados y animaciones.
- **Base64**: integración de los recursos gráficos en la interfaz.

## Privacidad y funcionamiento del sorteo

Los nombres de los participantes son datos personales. No publiques archivos con datos reales en un repositorio público ni permitas su visualización sin la autorización correspondiente. Para cargar automáticamente el JSON en el despliegue actual, el archivo debe estar disponible en el servidor; utiliza datos ficticios si la aplicación es pública o restringe el acceso al repositorio y a la aplicación cuando utilices datos reales.

El sorteo se realiza de forma independiente en cada sesión. Los resultados no se comparten entre usuarios ni se almacenan permanentemente. La aplicación no incorpora un mecanismo de autenticación propio para restringir quién puede realizar el sorteo.

---

**IT Academy · Data Analytics**

🎄 ¡Felices fiestas y mucha suerte en el reto!
