import streamlit as st
import datetime

# Título y configuración de la web
st.set_page_config(page_title="App Cenas", page_icon="💳")
st.title("💳 Calculadora de Cenas Web")

# Entradas de datos limpias
precio = st.number_input("¿Precio total de la cuenta?", min_value=0.0, step=0.01)
comensales = st.number_input("¿Cuántos sois?", min_value=1, step=1)
nombres_raw = st.text_area("Escribe los nombres (uno por línea o separados por comas)")

if st.button("Calcular"):
    if nombres_raw:
        # Lógica de procesamiento de nombres
        lista = [n.strip().capitalize() for n in nombres_raw.replace("\n", ",").split(",") if n.strip()]
        lista.sort()
        invitados = ", ".join(lista)
        
        # Cálculos matemáticos
        total_pp = precio / comensales
        
        # Resultados con diseño web
        st.divider()
        st.header(f"Resultado: {total_pp:.2f} € por persona")
        st.info(f"Invitados: {invitados}")
        
        # Alertas de precio con colores
        if total_pp > 35:
            st.error("⚠️ Un poco caro quizá...")
        elif total_pp > 20:
            st.warning("🍴 Buena cena")
        else:
            st.success("✅ ¡Enhorabuena, ahorraste!")
            
        # Guardar en el historial
        ahora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
        with open("registro_web.txt", "a") as f:
            f.write(f"[{ahora}] {invitados} | Total: {precio}€ | PP: {total_pp:.2f}€\n")
        st.caption("Ticket guardado en el servidor.")
