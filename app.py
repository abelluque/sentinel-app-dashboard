import streamlit as st
import requests
import pandas as pd
import os

# 1. Configuración de la página
st.set_page_config(
    page_title="Sentinel - Dashboard de Intenciones",
    page_icon="📱",
    layout="wide"
)

st.title("📱 Sentinel: Clasificador de Intenciones")
st.markdown("Plataforma de IA para **Movistar Argentina**.")

# 2. Configuración de la API
# Usamos el nombre del servicio interno de OpenShift
API_URL = os.getenv("SENTINEL_API_URL", "http://sentinel-api.sentinel-t-moviles.svc.cluster.local:8080/predict")

# 3. Interfaz de usuario
user_input = st.text_area("Mensaje del cliente:", placeholder="Escriba aquí el reclamo...", height=150)

if st.button("Analizar con BETO"):
    if user_input:
        with st.spinner('Procesando...'):
            try:
                # Llamada a tu microservicio FastAPI
                response = requests.post(API_URL, json={"text": user_input}, timeout=10)
                response.raise_for_status()
                result = response.json()
                
                # Mostrar resultados
                col1, col2 = st.columns(2)
                col1.metric("Categoría Detectada", result["label"])
                col2.metric("Confianza", f"{round(result['score'] * 100, 2)}%")
                
                if result['score'] > 0.7:
                    st.success("✅ Predicción confiable.")
                else:
                    st.warning("⚠️ Confianza baja, requiere revisión.")
                    
            except Exception as e:
                st.error(f"❌ Error al conectar con la API: {str(e)}")
    else:
        st.info("Por favor, ingrese un texto.")

st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Telefonica_Logo.svg/1200px-Telefonica_Logo.svg.png", width=150)