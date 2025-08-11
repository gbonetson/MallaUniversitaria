import streamlit as st
from data import data, Materia

# ---------- CONFIG ----------
st.set_page_config(page_title="Malla Universitaria", layout="wide")
st.markdown("""
    <style>
    html, body, [class*="css"]  {
        background-color: #fce4ec;
        color: #6a1b9a;
        font-family: 'Segoe UI', sans-serif;
    }
    .materia-btn {
        border: none;
        border-radius: 10px;
        padding: 8px 16px;
        color: white;
        font-weight: bold;
        cursor: pointer;
        margin: 4px;
        display: inline-block;
        width: 100%;
        text-align: center;
    }
    .materia-bloqueada {
        background-color: #f8bbd0; /* rosa */
        cursor: not-allowed;
        opacity: 0.6;
    }
    .materia-desbloqueada {
        background-color: #ce93d8; /* lila */
    }
    .materia-aprobada {
        background-color: #7b1fa2; /* violeta */
    }
    button.materia-btn:focus {
        outline: none;
        box-shadow: 0 0 0 2px #ab47bc;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- DATA ----------
malla_datos = data()

# ---------- INICIALIZAR ----------
if 'materias' not in st.session_state:
    materias = {}
    for codigo, datos in malla_datos.items():
        m = Materia(codigo, datos["nombre"], datos["anio"], datos["cuatrimestre"], datos["correlativas"])
        materias[codigo] = m
    st.session_state.materias = materias

# ---------- FUNCIONES ----------
def puede_desbloquear(mat, materias):
    # Si no tiene correlativas, está desbloqueada
    if not mat.correlativas:
        return True
    # Está desbloqueada si todas sus correlativas están aprobadas
    return all(materias[c].aprobada for c in mat.correlativas)

def actualizar_estado():
    # Primero bloqueamos todas
    for mat in st.session_state.materias.values():
        mat.desbloqueada = False
    # Luego desbloqueamos las que puedan cursarse (correlativas aprobadas o sin correlativas)
    for mat in st.session_state.materias.values():
        if mat.aprobada:
            mat.desbloqueada = True  # una materia aprobada está desbloqueada para la interfaz (por si la desmarcan)
        else:
            mat.desbloqueada = puede_desbloquear(mat, st.session_state.materias)
    

def toggle_aprobada(codigo):
    mat = st.session_state.materias[codigo]

    if mat.aprobada:
        # Si estaba aprobada, la desmarcamos
        mat.aprobada = False
    else:
        # Si estaba desbloqueada, la marcamos aprobada
        if mat.desbloqueada:
            mat.aprobada = True
        else:
            # Si está bloqueada no hacemos nada
            return

    # Después de cambiar una materia, actualizamos estados correlativos
    actualizar_estado()

def render_materia(mat: Materia):
    estilo = "materia-btn"
    if mat.aprobada:
        estilo += " materia-aprobada"
    elif mat.desbloqueada:
        estilo += " materia-desbloqueada"
    else:
        estilo += " materia-bloqueada"

    # Se hace clic en el botón → toggle
    if st.button(mat.nombre, key=f"btn_{mat.codigo}", disabled=not (mat.desbloqueada or mat.aprobada)):
        toggle_aprobada(mat.codigo)
        st.rerun() #actualizar desp del clic
       
    # Mostrar el botón nuevamente con su estilo actualizado (misma posición, pero con div y color)
    st.markdown(f"<div class='{estilo}'>{mat.nombre}</div>", unsafe_allow_html=True)

# ---------- UI ----------
st.title("📚 Malla Universitaria para 💜 Lety 💜 ")
st.subheader("Hacé clic en una materia para marcarla como aprobada o ver qué desbloquea")

if st.button("↩️ Deshacer aprobados"):
    for m in st.session_state.materias.values():
        m.aprobada = False
    st.rerun()

actualizar_estado()
for anio in range(1, 5):
    with st.container():
        st.markdown(f"## {anio}° Año")
        cols = st.columns(2)
        for cuat in [1, 2]:
            with cols[cuat-1]:
                st.markdown(f"#### {cuat}° Cuatrimestre")
                for mat in st.session_state.materias.values():
                    if mat.anio == anio and mat.cuatrimestre == cuat:
                        render_materia(mat)
                        


# ---------- FOOTER ----------
st.markdown("---")
st.markdown("Hecho con 💜 para mi amorcito")
