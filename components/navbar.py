import streamlit as st
from pathlib import Path
import base64

def render_navbar():
    # 0. Control del historial de navegación
    if "page_history" not in st.session_state:
        st.session_state.page_history = []
    
    current = st.session_state.get("current_page", "home")
    if "last_tracked_page" not in st.session_state:
        st.session_state.last_tracked_page = current

    # Si el usuario cambió de página desde otro botón (ej. "Conócelos"), guarda la anterior
    if current != st.session_state.last_tracked_page:
        st.session_state.page_history.append(st.session_state.last_tracked_page)
        st.session_state.last_tracked_page = current

    # 1. Calcular la ruta absoluta del logo
    current_dir = Path(__file__).parent.resolve()
    project_root = current_dir.parent
    logo_path = project_root / "assets" / "navbar.png"

    logo_src = ""
    if logo_path.exists():
        try:
            with open(logo_path, "rb") as f:
                encoded_logo = base64.b64encode(f.read()).decode("utf-8")
            mime_type = "image/png" if logo_path.suffix.lower() == ".png" else "image/jpeg"
            logo_src = f"data:{mime_type};base64,{encoded_logo}"
        except Exception:
            pass

    # Páginas del menú y su color (los colores de los primeros 5 derechos, en orden)
    items = [
        ("Inicio", "home"),
        ("Derechos", "seleccion"),
        ("Actividad", "actividad"),
        ("CPI", "cpi"),
        ("EA", "ea"),
    ]
    colores_menu = ["#B05858", "#A2D38E", "#FBE987", "#CE6A6B", "#C7F3EC"]

    css_items = ""
    for (_, page_key), color in zip(items, colores_menu):
        css_items += f"        .st-key-nav_{page_key} button {{ background-color: {color} !important; }}\n"
        if page_key == current:
            # La página actual lleva un anillo blanco
            css_items += f"        .st-key-nav_{page_key} button {{ box-shadow: 0 0 0 3px #ffffff !important; }}\n"

    # 2. CSS completo y ordenado
    st.html("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap');

        /* Oculta la barra superior por defecto */
        header[data-testid="stHeader"] {
            display: none;
        }

        /* Fija el navbar arriba */
        .st-key-mi_navbar {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            right: 0 !important;
            width: 100vw !important;
            background-color: #000000 !important;
            padding: 10px 16px !important;
            z-index: 9999 !important;
            border-bottom: 1px solid #222222;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
        }

        /* Evita que las columnas se apilen en teléfonos */
        .st-key-mi_navbar div[data-testid="stHorizontalBlock"] {
            width: 100% !important;
            display: flex !important;
            flex-direction: row !important;
            flex-wrap: nowrap !important;
            justify-content: space-between !important;
            align-items: center !important;
            gap: 8px !important;
        }

        /* Centra verticalmente todos los contenedores internos */
        .st-key-mi_navbar div[data-testid="stColumn"] > div,
        .st-key-mi_navbar div[data-testid="stVerticalBlock"],
        .st-key-mi_navbar div[data-testid="stElementContainer"],
        .st-key-mi_navbar div[data-testid="stMarkdownContainer"] {
            display: flex !important;
            align-items: center !important;
            margin-bottom: 0 !important;
            padding-bottom: 0 !important;
            min-height: 0 !important;
        }

        /* Columna izquierda (Logo) */
        .st-key-mi_navbar > div > div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:first-child {
            width: auto !important;
            min-width: fit-content !important;
            flex: 0 1 auto !important;
            display: flex !important;
            justify-content: flex-start !important;
            align-items: center !important;
        }

        /* Elimina el espacio fantasma debajo de la imagen y fija su altura */
        .st-key-mi_navbar img {
            display: block !important;
            height: 38px !important;
            width: auto !important;
            margin: 0 !important;
            object-fit: contain;
        }

        /* Columna derecha (Flecha + Menú): empuja ambos botones al extremo derecho */
        .st-key-mi_navbar > div > div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:last-child,
        .st-key-mi_navbar > div > div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:last-child > div,
        .st-key-mi_navbar > div > div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:last-child div[data-testid="stVerticalBlock"],
        .st-key-mi_navbar > div > div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:last-child div[data-testid="stElementContainer"] {
            width: auto !important;
            min-width: fit-content !important;
            flex: 0 1 auto !important;
            display: flex !important;
            justify-content: flex-end !important;
            align-items: center !important;
            margin-left: auto !important;
            padding-right: 0 !important;
        }

        /* Columnas internas de acciones (Flecha y Menú) */
        .st-key-mi_navbar div[data-testid="stHorizontalBlock"] div[data-testid="stHorizontalBlock"] {
            gap: 8px !important;
            justify-content: flex-end !important;
        }

        .st-key-mi_navbar div[data-testid="stHorizontalBlock"] div[data-testid="stHorizontalBlock"] div[data-testid="stColumn"] {
            width: auto !important;
            min-width: fit-content !important;
            flex: 0 0 auto !important;
        }

        /* Estilo unificado para el botón de flecha y el botón del menú (38px) */
        .st-key-mi_navbar div[data-testid="stPopover"] button,
        .st-key-btn_volver button {
            height: 38px !important;
            min-height: 38px !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            background-color: #111111 !important;
            color: #ffffff !important;
            border: 1px solid #333333 !important;
            border-radius: 8px !important;
            padding: 0 14px !important;
            margin: 0 !important;
            font-size: 1rem !important;
            font-weight: 600 !important;
            white-space: nowrap !important;
            width: auto !important;
        }

        .st-key-mi_navbar div[data-testid="stPopover"] button:hover,
        .st-key-btn_volver button:hover {
            background-color: #222222 !important;
            border-color: #555555 !important;
        }

        /* Estilo cuando la flecha está deshabilitada (en la primera página) */
        .st-key-btn_volver button:disabled {
            opacity: 0.35 !important;
            cursor: not-allowed !important;
            background-color: #111111 !important;
        }

        /* ---------- Menú desplegable: fondo negro y píldoras de colores ---------- */
        div[data-baseweb="popover"]:has(div[data-testid="stPopoverBody"]),
        div[data-baseweb="popover"]:has(div[data-testid="stPopoverBody"]) > div {
            background-color: #000000 !important;
            border-radius: 16px !important;
        }

        /* El ancho del menú se ajusta a la palabra más larga */
        div[data-testid="stPopoverBody"] {
            background-color: #000000 !important;
            border: 1px solid #222222 !important;
            border-radius: 16px !important;
            padding: 12px !important;
            width: max-content !important;
            min-width: 0 !important;
            max-width: calc(100vw - 24px) !important;
        }

        div[data-testid="stPopoverBody"] div[data-testid="stVerticalBlock"] {
            gap: 10px !important;
        }

        div[data-testid="stPopoverBody"] div[data-testid="stElementContainer"],
        div[data-testid="stPopoverBody"] div[data-testid="stButton"] {
            width: 100% !important;
        }

        /* Casillas en forma de píldora */
        div[data-testid="stPopoverBody"] button {
            width: 100% !important;
            height: 44px !important;
            min-height: 44px !important;
            padding: 0 22px !important;
            border: none !important;
            border-radius: 999px !important;
            color: #050505 !important;
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.35);
            transition: filter 0.15s ease, transform 0.15s ease;
        }

        div[data-testid="stPopoverBody"] button:hover {
            filter: brightness(0.93);
            transform: translateY(-1px);
        }

        div[data-testid="stPopoverBody"] button p {
            font-family: 'Space Mono', 'Courier New', monospace !important;
            font-size: 1.05rem !important;
            font-weight: 700 !important;
            color: #050505 !important;
            margin: 0 !important;
            white-space: nowrap !important;
            text-align: center !important;
        }

        /* Color de cada casilla (se genera según la lista de páginas) */
/*__COLORES_MENU__*/

        /* Empuja el contenido principal hacia abajo */
        .block-container {
            padding-top: 80px !important;
        }

        /* Ajustes específicos para pantallas de teléfono (siempre al final) */
        @media (max-width: 768px) {
            .st-key-mi_navbar {
                padding: 8px 12px !important;
            }
            
            /* Iguala altura del logo, flecha y menú a 32px en móvil */
            .st-key-mi_navbar img {
                height: 32px !important;
            }

            .st-key-mi_navbar div[data-testid="stPopover"] button,
            .st-key-btn_volver button {
                height: 32px !important;
                min-height: 32px !important;
                padding: 0 10px !important;
                font-size: 0.9rem !important;
            }

            div[data-testid="stPopoverBody"] button {
                height: 40px !important;
                min-height: 40px !important;
                padding: 0 18px !important;
            }

            div[data-testid="stPopoverBody"] button p {
                font-size: 0.95rem !important;
            }

            .block-container {
                padding-top: 68px !important;
                padding-left: 1rem !important;
                padding-right: 1rem !important;
            }
        }
    </style>
    """.replace("/*__COLORES_MENU__*/", css_items))

    # 3. Estructura del Navbar
    with st.container(key="mi_navbar"):
        col_logo, col_acciones = st.columns([1, 1])

        with col_logo:
            # Muestra el logo únicamente cuando NO estés en "home"
            if current != "home":
                if logo_src:
                    st.markdown(
                        f'<img src="{logo_src}" style="border-radius: 6px;">',
                        unsafe_allow_html=True
                    )
                else:
                    st.markdown('<div style="font-size: 1.5rem; color: white; line-height: 1;">⚖️</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div style="height: 38px;"></div>', unsafe_allow_html=True)

        with col_acciones:
            # Subcolumnas para alinear la flecha justo a la izquierda del menú
            col_back, col_menu = st.columns([1, 1])

            with col_back:
                hay_historial = len(st.session_state.page_history) > 0
                if st.button("←", key="btn_volver", disabled=not hay_historial):
                    pagina_anterior = st.session_state.page_history.pop()
                    st.session_state.current_page = pagina_anterior
                    st.session_state.last_tracked_page = pagina_anterior
                    st.rerun()

            with col_menu:
                with st.popover("☰"):
                    for label, page in items:
                        is_active = st.session_state.get("current_page") == page
                        btn_type = "primary" if is_active else "secondary"

                        if st.button(
                            label,
                            key=f"nav_{page}",
                            use_container_width=True,
                            type=btn_type
                        ):
                            if page != current:
                                st.session_state.page_history.append(current)
                                st.session_state.current_page = page
                                st.session_state.last_tracked_page = page
                                st.rerun()
