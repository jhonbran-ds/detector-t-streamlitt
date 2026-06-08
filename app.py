import streamlit as st
import numpy as np
import pandas as pd

st.title("🤖 Clasificador de Letras T")

st.write("Sistema interactivo para clasificar imágenes binarias como T o No T.")

# ---------------------------------------------------
# IMÁGENES
# ---------------------------------------------------

imagenes = {

    "T Perfecta": {
        "matriz": np.array([
            [1,1,1],
            [0,1,0],
            [0,1,0]
        ]),
        "real": "T"
    },

    "T Gruesa": {
        "matriz": np.array([
            [1,1,1],
            [1,1,1],
            [0,1,0]
        ]),
        "real": "T"
    },

    "T Incompleta": {
        "matriz": np.array([
            [1,1,1],
            [0,1,0],
            [0,0,0]
        ]),
        "real": "T"
    },

    "Cruz": {
        "matriz": np.array([
            [0,1,0],
            [1,1,1],
            [0,1,0]
        ]),
        "real": "No T"
    },

    "L": {
        "matriz": np.array([
            [1,0,0],
            [1,0,0],
            [1,1,1]
        ]),
        "real": "No T"
    },

    "Cuadrado": {
        "matriz": np.array([
            [1,1,1],
            [1,0,1],
            [1,1,1]
        ]),
        "real": "No T"
    }
}

# ---------------------------------------------------
# PESOS
# ---------------------------------------------------

st.sidebar.header("⚙️ Ajuste de Pesos")

pesos = np.zeros((3,3))

for i in range(3):
    for j in range(3):

        pesos[i][j] = st.sidebar.slider(
            f"Peso ({i},{j})",
            -5.0,
            5.0,
            1.0,
            0.1
        )

# ---------------------------------------------------
# THRESHOLD
# ---------------------------------------------------

threshold = st.sidebar.slider(
    "Threshold",
    -20.0,
    20.0,
    5.0,
    0.1
)

# ---------------------------------------------------
# FUNCIÓN DE PUNTAJE
# ---------------------------------------------------

def calcular_puntaje(imagen, pesos):

    return np.sum(imagen * pesos)

# ---------------------------------------------------
# RESULTADOS
# ---------------------------------------------------

st.subheader("📋 Resultados de Clasificación")

resultados = []

correctos = 0

for nombre, datos in imagenes.items():

    imagen = datos["matriz"]

    clase_real = datos["real"]

    puntaje = calcular_puntaje(imagen, pesos)

    decision = "T" if puntaje >= threshold else "No T"

    correcto = decision == clase_real

    if correcto:
        correctos += 1

    resultados.append({

        "Imagen": nombre,
        "Puntaje": round(puntaje,2),
        "Threshold": threshold,
        "Decisión": decision,
        "Real": clase_real,
        "Correcto": "✅" if correcto else "❌"

    })

# ---------------------------------------------------
# MOSTRAR TABLA
# ---------------------------------------------------

df = pd.DataFrame(resultados)

st.dataframe(df)

# ---------------------------------------------------
# CONTADOR
# ---------------------------------------------------

st.metric("Clasificaciones Correctas", f"{correctos}/6")

# ---------------------------------------------------
# MATRIZ DE PESOS
# ---------------------------------------------------

st.subheader("🧮 Matriz de Pesos")

st.dataframe(pd.DataFrame(pesos))

# ---------------------------------------------------
# MOSTRAR IMÁGENES
# ---------------------------------------------------

st.subheader("🖼️ Imágenes Utilizadas")

for nombre, datos in imagenes.items():

    st.write(f"### {nombre}")

    st.dataframe(pd.DataFrame(datos["matriz"]))