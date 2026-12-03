import streamlit as st
from pathlib import Path
import html
import math
import random

# --------------------------------------------------
# Preguntas (las opciones ya están en el orden en que se mostrarán)
# "correcta" es la posición de la opción correcta (0 = primera, 1 = segunda, 2 = tercera)
# --------------------------------------------------
PREGUNTAS = [
    {
        "texto": (
            'Un funcionario le dice a Wilfredo: "Tú no tienes derechos porque piensas '
            'distinto a mí". Wilfredo, bien tranquilo, le contesta que todo el mundo '
            'tiene derechos, sin excepción, aunque la opinión no le guste al funcionario. '
            '¿Qué derecho está defendiendo Wilfredo?'
        ),
        "opciones": [
            "Derecho al trabajo",
            "Derecho a tener derechos",
            "Derecho a la educación",
        ],
        "correcta": 1,
    },
    {
        "texto": (
            "En la escuela pública le dicen a Carla que tiene que pagar para matricularse "
            "en sexto grado. Su abuela le recuerda que la escuela primaria y la secundaria "
            "tienen que ser gratis. ¿A qué derecho se refiere la abuela?"
        ),
        "opciones": [
            "Derecho a la dignidad",
            "Derecho al acceso a la justicia",
            "Derecho a la educación",
        ],
        "correcta": 2,
    },
    {
        "texto": (
            "Pedro lleva tres meses pidiendo el contrato de la obra del puente que están "
            "haciendo frente a su casa. Lo único que le contestan es \"estamos evaluando su "
            "solicitud, vuelva la semana que viene\", y así pasan cuatro. ¿Qué derecho le "
            "están negando a don Pedro?"
        ),
        "opciones": [
            "Derecho al acceso a la información",
            "Derecho a la participación política",
            "Derecho al trabajo",
        ],
        "correcta": 0,
    },
    {
        "texto": (
            "En la comunidad les preguntan de qué color pintar los bancos de la plaza, pero "
            "el cierre de la escuela del barrio ya lo decidieron sin consultarle a nadie. "
            "¿Qué derecho están reclamando?"
        ),
        "opciones": [
            "Derecho a la dignidad",
            "Derecho al trabajo",
            "Derecho a la participación política",
        ],
        "correcta": 2,
    },
    {
        "texto": (
            "A Rosa le dicen que los tribunales son solo para el que pueda pagar al abogado "
            "más caro, y que lo suyo es \"buscarse un milagro\". Rosa no se deja y responde "
            "que todo el mundo tiene que poder usar las herramientas legales para proteger "
            "sus derechos, tenga dinero o no. ¿Qué derecho está reclamando?"
        ),
        "opciones": [
            "Derecho al acceso a la información",
            "Derecho al acceso a la justicia",
            "Derecho a la educación",
        ],
        "correcta": 1,
    },
    {
        "texto": (
            "Ana trabaja doce horas diarias, sin que le paguen las horas extra y en un local "
            "sin salida de emergencia. El jefe le dice que la paga es \"la experiencia\". Ana "
            "pide una paga justa, un lugar seguro y que no la discriminen. ¿Qué derecho está "
            "reclamando?"
        ),
        "opciones": [
            "Derecho al trabajo",
            "Derecho a tener derechos",
            "Derecho a la participación política",
        ],
        "correcta": 0,
    },
    {
        "texto": (
            "En una tienda, a una clienta la atienden con una sonrisa y hasta le ofrecen "
            "café. A Alfredo, por cómo se ve, lo ignoran como si fuera un mueble. Él les "
            "dice que merece el mismo respeto que cualquiera, simplemente por ser persona. "
            "¿Qué derecho está en juego?"
        ),
        "opciones": [
            "Derecho al acceso a la información",
            "Derecho a la dignidad",
            "Derecho al trabajo",
        ],
        "correcta": 1,
    },
]

TOTAL = len(PREGUNTAS)

# --------------------------------------------------
# Estilos
# --------------------------------------------------
ESTILOS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap');

    /* Columna centrada del quiz */
    .st-key-quiz_root,
    .st-key-quiz_resultado {
        max-width: 480px;
        margin: 0 auto;
    }

    /* ---------- Encabezado: flecha atrás · título · flecha adelante ---------- */
    .st-key-quiz_header div[data-testid="stHorizontalBlock"] {
        flex-wrap: nowrap !important;
        align-items: center !important;
        gap: 8px !important;
    }

    .st-key-quiz_header div[data-testid="stColumn"] {
        min-width: 0 !important;
    }

    .st-key-quiz_header div[data-testid="stColumn"]:first-child,
    .st-key-quiz_header div[data-testid="stColumn"]:last-child {
        flex: 0 0 40px !important;
        width: 40px !important;
    }

    .st-key-quiz_header div[data-testid="stColumn"]:nth-child(2) {
        flex: 1 1 auto !important;
        width: auto !important;
    }

    .quiz-titulo {
        font-family: 'Space Mono', 'Courier New', monospace;
        font-size: 1.3rem;
        font-weight: 700;
        color: #050505;
        text-align: center;
        line-height: 1.2;
    }

    /* Flechas redondas */
    .st-key-quiz_prev button,
    .st-key-quiz_next button,
    .st-key-quiz_enviar button {
        width: 36px !important;
        height: 36px !important;
        min-height: 36px !important;
        padding: 0 !important;
        border-radius: 50% !important;
        border: none !important;
        background-color: #EBB5D6 !important;
        color: #050505 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        box-shadow: 0 2px 5px rgba(0, 0, 0, 0.15);
    }

    /* La flecha de la última pregunta (enviar) va en azul grisáceo */
    .st-key-quiz_enviar button {
        background-color: #82B2BD !important;
    }

    .st-key-quiz_prev button p,
    .st-key-quiz_next button p,
    .st-key-quiz_enviar button p {
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        line-height: 1 !important;
        margin: 0 !important;
        transform: translateY(-2px);
    }

    .st-key-quiz_prev button:hover,
    .st-key-quiz_next button:hover,
    .st-key-quiz_enviar button:hover {
        filter: brightness(0.95);
    }

    /* Flecha de avanzar deshabilitada mientras la pregunta no esté contestada */
    .st-key-quiz_next button:disabled,
    .st-key-quiz_enviar button:disabled {
        opacity: 0.35 !important;
        cursor: not-allowed !important;
        filter: none !important;
    }

    /* ---------- Imagen ---------- */
    .st-key-quiz_root div[data-testid="stImage"] {
        max-width: 340px !important;
        margin: 14px auto 18px auto !important;
        border-radius: 16px !important;
        overflow: hidden !important;
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.18) !important;
    }

    .st-key-quiz_root div[data-testid="stImage"] img {
        width: 100% !important;
        height: auto !important;
        display: block;
    }

    /* ---------- Tarjeta de la pregunta (marco negro, interior blanco) ---------- */
    .quiz-tarjeta {
        background-color: #050505;
        border-radius: 22px;
        padding: 10px;
        box-sizing: border-box;
        margin-bottom: 10px;
    }

    .quiz-tarjeta .interior {
        background-color: #ffffff;
        border-radius: 14px;
        padding: 16px 18px;
        font-family: 'Space Mono', 'Courier New', monospace;
        font-size: 1rem;
        font-weight: 700;
        line-height: 1.5;
        color: #050505;
        text-align: left;
    }

    /* ---------- Opciones (píldoras, mismo estilo que el menú de derechos) ---------- */
    .st-key-quiz_opciones {
        display: flex;
        flex-direction: column;
        gap: 22px;
        padding-left: 14px; /* Espacio para que el círculo sobresalga */
        margin: 18px 0 24px 0;
    }

    .st-key-quiz_opciones div[data-testid="stElementContainer"],
    .st-key-quiz_opciones div[data-testid="stButton"] {
        width: 100% !important;
    }

    .st-key-quiz_opciones button {
        position: relative !important;
        background-color: #050505 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 14px !important;
        padding: 14px 22px 14px 56px !important;
        height: 64px !important;
        width: 100% !important;
        max-width: 100% !important;
        box-sizing: border-box !important;
        text-align: left !important;
        justify-content: flex-start !important;
        align-items: center !important;
        overflow: visible !important;
        box-shadow: 0 3px 6px rgba(0, 0, 0, 0.12);
        transition: transform 0.2s ease, background-color 0.2s ease;
    }

    .st-key-quiz_opciones button > div,
    .st-key-quiz_opciones button div[data-testid="stMarkdownContainer"] {
        width: 100% !important;
        justify-content: flex-start !important;
        text-align: left !important;
    }

    .st-key-quiz_opciones button p {
        font-family: 'Space Mono', 'Courier New', monospace !important;
        font-size: 1.05rem !important;
        font-weight: 700 !important;
        color: #ffffff !important;
        line-height: 1.3 !important;
        margin: 0 !important;
        text-align: left !important;
    }

    .st-key-quiz_opciones button:hover {
        transform: translateX(4px);
        background-color: #161616 !important;
    }

    /* Círculo de color con anillo negro */
    .st-key-quiz_opciones button::before {
        content: "";
        position: absolute;
        left: -12px;
        top: 50%;
        transform: translateY(-50%);
        width: 38px;
        height: 38px;
        border-radius: 50%;
        border: 8px solid #050505;
        box-sizing: content-box;
        z-index: 2;
    }

    .st-key-quiz_opt_0 button::before { background-color: #B05858; }
    .st-key-quiz_opt_1 button::before { background-color: #FBE987; }
    .st-key-quiz_opt_2 button::before { background-color: #A2D38E; }

    /* ---------- Pantalla de resultados ---------- */
    .quiz-puntuacion-titulo {
        font-family: 'Space Mono', 'Courier New', monospace;
        font-size: 2.2rem;
        font-weight: 700;
        color: #050505;
        text-align: center;
        margin: 8px 0 4px 0;
    }

    .quiz-fuegos {
        position: relative;
        width: 100%;
        max-width: 280px;
        margin: 0 auto;
    }

    .quiz-fuegos svg {
        width: 100%;
        height: auto;
        display: block;
    }

    .quiz-fuegos .porcentaje {
        position: absolute;
        inset: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: 'Space Mono', 'Courier New', monospace;
        font-size: 3rem;
        font-weight: 700;
        color: #050505;
    }

    .quiz-mensaje {
        font-family: 'Space Mono', 'Courier New', monospace;
        font-size: 1.3rem;
        font-weight: 700;
        color: #050505;
        text-align: center;
        margin: 18px 0 4px 0;
    }

    .quiz-detalle {
        font-family: 'Space Mono', 'Courier New', monospace;
        font-size: 0.95rem;
        color: #3a3f45;
        text-align: center;
        margin-bottom: 18px;
    }

    /* Centra el botón "Volver" sin importar cómo Streamlit acomode su contenedor */
    .st-key-quiz_volver {
        width: 100% !important;
        display: flex !important;
        flex-direction: row !important;
        justify-content: center !important;
    }

    .st-key-quiz_volver div[data-testid="stButton"] {
        width: auto !important;
        display: flex !important;
        justify-content: center !important;
    }

    .st-key-quiz_volver button {
        background-color: #EBB5D6 !important;
        color: #050505 !important;
        border: none !important;
        border-radius: 14px !important;
        padding: 10px 26px !important;
        min-height: 0 !important;
        box-shadow: 0 3px 8px rgba(0, 0, 0, 0.12);
    }

    .st-key-quiz_volver button p {
        font-family: 'Space Mono', 'Courier New', monospace !important;
        font-size: 1.15rem !important;
        font-weight: 700 !important;
        color: #050505 !important;
        margin: 0 !important;
    }

    .st-key-quiz_volver button:hover {
        filter: brightness(0.95);
    }

    /* ---------- Teléfonos ---------- */
    @media (max-width: 768px) {
        .quiz-titulo {
            font-size: 1.05rem;
        }

        .quiz-tarjeta .interior {
            font-size: 0.9rem;
            padding: 14px 16px;
        }

        .st-key-quiz_opciones {
            gap: 16px;
        }

        .st-key-quiz_opciones button {
            height: 60px !important;
            padding: 10px 16px 10px 44px !important;
            border-radius: 12px !important;
        }

        .st-key-quiz_opciones button p {
            font-size: 0.9rem !important;
            line-height: 1.25 !important;
            white-space: normal !important;
            word-break: break-word !important;
        }

        .st-key-quiz_opciones button::before {
            left: -10px;
            width: 30px;
            height: 30px;
            border-width: 6px;
        }

        .quiz-puntuacion-titulo {
            font-size: 1.8rem;
        }

        .quiz-fuegos .porcentaje {
            font-size: 2.4rem;
        }
    }
</style>
"""


# --------------------------------------------------
# Estado y acciones
# --------------------------------------------------
def _iniciar_estado():
    st.session_state.setdefault("quiz_q", 0)
    st.session_state.setdefault("quiz_respuestas", {})
    st.session_state.setdefault("quiz_feedback", {})
    st.session_state.setdefault("quiz_terminado", False)
    st.session_state.setdefault("quiz_faltan", [])


def _ir(delta):
    # Para avanzar, la pregunta actual tiene que estar contestada
    if delta > 0 and st.session_state.quiz_q not in st.session_state.quiz_respuestas:
        return
    st.session_state.quiz_q += delta
    st.session_state.quiz_faltan = []


def _elegir(pregunta, opcion):
    st.session_state.quiz_respuestas[pregunta] = opcion
    correcta = PREGUNTAS[pregunta]["correcta"]
    if opcion == correcta:
        st.session_state.quiz_feedback[pregunta] = "¡Muy bien, sigue así!"
    else:
        st.session_state.quiz_feedback[pregunta] = random.choice(
            ["¡Intenta de nuevo!", "¡No te rindas!"]
        )
    st.session_state.quiz_faltan = []


def _enviar():
    faltan = [i + 1 for i in range(TOTAL) if i not in st.session_state.quiz_respuestas]
    if faltan:
        st.session_state.quiz_faltan = faltan
    else:
        st.session_state.quiz_faltan = []
        st.session_state.quiz_terminado = True


def _reiniciar():
    st.session_state.quiz_q = 0
    st.session_state.quiz_respuestas = {}
    st.session_state.quiz_feedback = {}
    st.session_state.quiz_terminado = False
    st.session_state.quiz_faltan = []


# --------------------------------------------------
# Gráfico de fuegos artificiales (SVG dorado)
# --------------------------------------------------
def _estrella(x, y, s):
    k = s * 0.28
    puntos = [
        (x, y - s), (x + k, y - k), (x + s, y), (x + k, y + k),
        (x, y + s), (x - k, y + k), (x - s, y), (x - k, y - k),
    ]
    return " ".join(f"{px:.1f},{py:.1f}" for px, py in puntos)


def _fuegos_svg():
    rng = random.Random(7)
    cx = cy = 130
    colores = ["#B8860B", "#C99700", "#E8B923", "#F6D365"]
    partes = []

    n = 64
    for i in range(n):
        ang = 2 * math.pi * i / n + rng.uniform(-0.03, 0.03)
        largo = i % 2 == 0
        r1 = rng.uniform(12, 30)
        r2 = rng.uniform(88, 124) if largo else rng.uniform(58, 90)
        grosor = rng.uniform(1.6, 3.0) if largo else rng.uniform(0.9, 1.8)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        x2, y2 = cx + r2 * math.cos(ang), cy + r2 * math.sin(ang)
        partes.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{rng.choice(colores)}" stroke-width="{grosor:.1f}" '
            f'stroke-linecap="round" opacity="0.92"/>'
        )

    for _ in range(26):
        ang = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(50, 126)
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        if rng.random() < 0.55:
            partes.append(
                f'<polygon points="{_estrella(x, y, rng.uniform(3, 7))}" '
                f'fill="{rng.choice(colores)}" opacity="0.95"/>'
            )
        else:
            partes.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(1.2, 2.6):.1f}" '
                f'fill="{rng.choice(colores)}" opacity="0.9"/>'
            )

    return (
        '<svg viewBox="0 0 260 260" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        '<defs><radialGradient id="quiz-halo">'
        '<stop offset="0%" stop-color="#D9D9D9" stop-opacity="1"/>'
        '<stop offset="75%" stop-color="#D9D9D9" stop-opacity="0.9"/>'
        '<stop offset="100%" stop-color="#D9D9D9" stop-opacity="0"/>'
        '</radialGradient></defs>'
        + "".join(partes)
        + f'<circle cx="{cx}" cy="{cy}" r="46" fill="url(#quiz-halo)"/>'
        "</svg>"
    )


# --------------------------------------------------
# Vistas
# --------------------------------------------------
def _mostrar_pregunta(imagen_dir):
    q = st.session_state.quiz_q
    pregunta = PREGUNTAS[q]
    seleccion = st.session_state.quiz_respuestas.get(q)

    # Resalta la opción elegida (el anillo del círculo y la píldora se vuelven rosados)
    if seleccion is not None:
        st.html(
            f"""
            <style>
                .st-key-quiz_opt_{seleccion} button {{
                    background-color: #1c1c1c !important;
                    box-shadow: 0 0 0 3px #EBB5D6 !important;
                }}
                .st-key-quiz_opt_{seleccion} button::before {{
                    border-color: #EBB5D6 !important;
                }}
            </style>
            """
        )

    with st.container(key="quiz_root"):
        # Progreso del cuestionario: se actualiza al avanzar de pregunta.
        progreso = (q + 1) / TOTAL
        st.markdown(
            f'<div style="font-family: Space Mono, monospace; font-weight: 700; color: #050505; '
            f'margin: 0 0 6px 0;">Progreso: {q + 1} de {TOTAL}</div>',
            unsafe_allow_html=True,
        )
        st.progress(progreso)

        # Encabezado con flechas
        with st.container(key="quiz_header"):
            col_atras, col_titulo, col_adelante = st.columns([1, 6, 1])
            with col_atras:
                if q > 0:
                    st.button("‹", key="quiz_prev", on_click=_ir, args=(-1,))
            with col_titulo:
                st.html('<div class="quiz-titulo">¿Conoces tus derechos?</div>')
            with col_adelante:
                if q < TOTAL - 1:
                    st.button(
                        "›", key="quiz_next", on_click=_ir, args=(1,),
                        disabled=seleccion is None,
                    )
                else:
                    st.button(
                        "›", key="quiz_enviar", on_click=_enviar,
                        disabled=seleccion is None,
                    )

        # Imagen de la pregunta
        imagen_path = imagen_dir / f"{q + 1}.png"
        if imagen_path.exists():
            st.image(str(imagen_path))
        else:
            st.warning(f"No se encontró la imagen en: assets/Img-Quiz/{q + 1}.png")

        # Texto de la pregunta
        st.html(
            f"""
            <div class="quiz-tarjeta">
                <div class="interior">{html.escape(pregunta["texto"])}</div>
            </div>
            """
        )

        # Opciones
        with st.container(key="quiz_opciones"):
            for j, texto in enumerate(pregunta["opciones"]):
                st.button(texto, key=f"quiz_opt_{j}", on_click=_elegir, args=(q, j))

        # Feedback inmediato después de seleccionar una respuesta.
        feedback = st.session_state.quiz_feedback.get(q)
        if feedback:
            es_correcta = st.session_state.quiz_respuestas.get(q) == pregunta["correcta"]
            if es_correcta:
                st.success(feedback)
            else:
                st.warning(feedback)

        # Aviso si intentan enviar con preguntas sin responder
        faltan = st.session_state.quiz_faltan
        if faltan:
            lista = ", ".join(str(n) for n in faltan)
            if len(faltan) == 1:
                st.warning(f"Aún te falta responder la pregunta {lista}.")
            else:
                st.warning(f"Aún te falta responder las preguntas {lista}.")


def _mostrar_resultado():
    respuestas = st.session_state.quiz_respuestas
    correctas = sum(
        1 for i, p in enumerate(PREGUNTAS) if respuestas.get(i) == p["correcta"]
    )
    porcentaje = round(100 * correctas / TOTAL)

    if porcentaje >= 70:
        mensaje = "¡Tú sí que sabes!"
    elif porcentaje >= 40:
        mensaje = "¡Vas por buen camino!"
    else:
        mensaje = "¡Dale, que tú puedes!"

    with st.container(key="quiz_resultado"):
        st.html('<div class="quiz-puntuacion-titulo">Puntuación</div>')
        st.html(
            f"""
            <div class="quiz-fuegos">
                {_fuegos_svg()}
                <div class="porcentaje">{porcentaje}%</div>
            </div>
            """
        )
        st.html(
            f"""
            <div class="quiz-mensaje">{mensaje}</div>
            <div class="quiz-detalle">{correctas} de {TOTAL} respuestas correctas</div>
            """
        )
        st.button("Volver", key="quiz_volver", on_click=_reiniciar)


def show():
    _iniciar_estado()

    # Imágenes en assets/Img-Quiz/1.png ... 7.png
    current_dir = Path(__file__).parent.resolve()
    project_root = current_dir.parent
    imagen_dir = project_root / "assets" / "Img-Quiz"

    st.html(ESTILOS)

    if st.session_state.quiz_terminado:
        _mostrar_resultado()
    else:
        _mostrar_pregunta(imagen_dir)
