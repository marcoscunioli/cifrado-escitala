import streamlit as st
import os

# --- Funciones de Cifrado/Descifrado de Escítala ---

def escitala_cifrar(mensaje, columnas):
    """Cifra un mensaje usando la técnica de la escítala espartana con relleno obligatorio"""
    mensaje = mensaje.replace(" ", "").upper()  # Eliminar espacios y convertir a mayúsculas
    longitud_original = len(mensaje)  # Guardamos la longitud original
    filas = -(-longitud_original // columnas)  # Redondeo hacia arriba
    matriz = [['' for _ in range(columnas)] for _ in range(filas)]

    # Llenar la matriz en orden fila-columna con relleno obligatorio
    index = 0
    for i in range(filas):
        for j in range(columnas):
            if index < longitud_original:
                matriz[i][j] = mensaje[index]
                index += 1
            else:
                matriz[i][j] = 'X'  # Se agrega relleno obligatorio

    # Leer en orden columna-fila para cifrar
    texto_cifrado = ''.join(matriz[i][j] for j in range(columnas) for i in range(filas))

    return texto_cifrado, matriz

def escitala_descifrar(mensaje_cifrado, columnas):
    """Descifra un mensaje cifrado con la escítala eliminando el relleno"""
    filas = -(-len(mensaje_cifrado) // columnas)  # Redondeo hacia arriba
    matriz = [['' for _ in range(columnas)] for _ in range(filas)]

    # Llenar la matriz en orden columna-fila (proceso inverso al cifrado)
    index = 0
    for j in range(columnas):
        for i in range(filas):
            if index < len(mensaje_cifrado):
                matriz[i][j] = mensaje_cifrado[index]
                index += 1

    # Leer en orden fila-columna para descifrar correctamente
    texto_descifrado = ''.join(matriz[i][j] for i in range(filas) for j in range(columnas))

    # Eliminar caracteres de relleno ('X' al final)
    return texto_descifrado.rstrip("X")

# --- Interfaz de Usuario de Streamlit ---

st.set_page_config(page_title="Cifrador de Escítala", layout="centered")

# Modificación aquí: solo un candado al inicio del título
st.title("🔐 Cifrador de Escítala Espartana")
st.markdown("---")
st.write("Script desarrollado por **Marcos Sebastian Cunioli** - Especialista en Ciberseguridad")
st.markdown("---")

# Sección de Cifrado
st.header("Cifrar Mensaje")
mensaje_original = st.text_area("Ingrese el mensaje a cifrar:", height=100, key="cifrar_mensaje")
columnas_cifrado = st.number_input(
    "Ingrese el número de columnas (clave para cifrado):",
    min_value=1,
    value=5,
    step=1,
    key="cifrar_columnas"
)

if st.button("Cifrar Mensaje", key="btn_cifrar"):
    if mensaje_original and columnas_cifrado > 0:
        texto_cifrado, matriz_cifrado = escitala_cifrar(mensaje_original, columnas_cifrado)
        st.success(f"**Texto cifrado:** `{texto_cifrado}`")

        st.subheader("Matriz utilizada para el cifrado:")
        matriz_str = ""
        for fila in matriz_cifrado:
            matriz_str += " ".join(fila) + "\n"
        st.code(matriz_str)

        # Botón para descargar el texto cifrado
        st.download_button(
            label="Descargar Texto Cifrado",
            data=texto_cifrado,
            file_name="mensaje_cifrado.txt",
            mime="text/plain"
        )
    else:
        st.warning("Por favor, ingrese un mensaje y un número de columnas válido para cifrar.")

st.markdown("---")

# Sección de Descifrado
st.header("Descifrar Mensaje")

# Opción para descifrar directamente o desde archivo
opcion_descifrado = st.radio(
    "¿Cómo desea descifrar el mensaje?",
    ("Ingresar texto cifrado directamente", "Cargar desde un archivo"),
    key="opcion_descifrado"
)

if opcion_descifrado == "Ingresar texto cifrado directamente":
    mensaje_cifrado_input = st.text_area("Ingrese el texto cifrado:", height=100, key="descifrar_input")
    columnas_descifrado_input = st.number_input(
        "Ingrese el número de columnas (clave para descifrado):",
        min_value=1,
        value=5,
        step=1,
        key="descifrar_columnas_input"
    )
    if st.button("Descifrar Texto", key="btn_descifrar_input"):
        if mensaje_cifrado_input and columnas_descifrado_input > 0:
            texto_descifrado = escitala_descifrar(mensaje_cifrado_input, columnas_descifrado_input)
            st.info(f"**Texto descifrado:** `{texto_descifrado}`")
        else:
            st.warning("Por favor, ingrese el texto cifrado y el número de columnas para descifrar.")

elif opcion_descifrado == "Cargar desde un archivo":
    archivo_cargado = st.file_uploader("Cargue un archivo de texto (.txt) con el mensaje cifrado:", type="txt", key="file_uploader")
    columnas_descifrado_file = st.number_input(
        "Ingrese el número de columnas (clave para descifrado del archivo):",
        min_value=1,
        value=5,
        step=1,
        key="descifrar_columnas_file"
    )
    if st.button("Descifrar Archivo", key="btn_descifrar_file"):
        if archivo_cargado is not None and columnas_descifrado_file > 0:
            # Leer el contenido del archivo
            contenido_archivo = archivo_cargado.read().decode("utf-8").strip()
            if contenido_archivo:
                texto_descifrado = escitala_descifrar(contenido_archivo, columnas_descifrado_file)
                st.info(f"**Texto descifrado desde archivo:** `{texto_descifrado}`")
            else:
                st.error("El archivo cargado está vacío o no se pudo leer.")
        else:
            st.warning("Por favor, cargue un archivo y un número de columnas válido para descifrar.")

st.markdown("---")
st.markdown("Una herramienta de criptografía clásica para fines educativos y demostrativos.")
