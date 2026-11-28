import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Telemetría y Mantenimiento - Renault Midlum",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Panel de Telemetría y Mantenimiento a Bordo")
st.caption("Vehículo Prototipo: Renault Midlum | Sensor: Technoton DFM 250D S7")

# --- BARRA LATERAL: SIMULADOR DE ENTRADAS ---
st.sidebar.header("⚙️ Simulador de Entradas (Sensor BLE)")

# Entradas del sensor
caudal_instantaneo = st.sidebar.slider(
    "Caudal Instantáneo (L/h)", 
    min_value=0.0, 
    max_value=60.0, 
    value=18.5, 
    step=0.5
)

horas_motor = st.sidebar.number_input(
    "Horas de Motor Acumuladas (H_mot)", 
    min_value=0, 
    value=235, 
    step=1
)

combustible_total_consumido = st.sidebar.number_input(
    "Total Combustible Consumido (Liters)", 
    min_value=0.0, 
    value=4347.5, 
    step=10.0
)

# --- CÁLCULOS Y LÓGICA DE NEGOCIO ---
# 1. Consumo Promedio por Hora de Motor
consumo_promedio_por_hora = (
    combustible_total_consumido / horas_motor if horas_motor > 0 else 0.0
)

# 2. Umbrales de Mantenimiento (Nivel A: Cada 250 horas)
UMBRAL_MANTENCION_A = 250
horas_para_mantencion = UMBRAL_MANTENCION_A - (horas_motor % UMBRAL_MANTENCION_A)

# --- PANEL PRINCIPAL: DATOS EN TIEMPO REAL ---
st.subheader("📊 Datos de Telemetría en Tiempo Real")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Caudal de Combustible Instantáneo",
        value=f"{caudal_instantaneo:.1f} L/h"
    )

with col2:
    st.metric(
        label="Horómetro Dinámico del Motor",
        value=f"{horas_motor} hrs"
    )

with col3:
    st.metric(
        label="Consumo Promedio por Hora de Motor",
        value=f"{consumo_promedio_por_hora:.2f} L/h_mot",
        help="Calculado a partir del acumulado del sensor Technoton DFM y las horas de motor"
    )

st.markdown("---")

# --- PANEL DE ESTADO Y ALERTAS ---
st.subheader("🚨 Estado y Alertas de Mantenimiento")

if horas_para_mantencion <= 0 or (horas_motor % UMBRAL_MANTENCION_A == 0):
    st.error(
        f"🔴 **ESTADO: ALERTA CRÍTICA (Nivel C)**\n\n"
        f"Se requiere servicio inmediato de aceite y filtros. "
        f"Horas alcanzadas: {horas_motor} hrs. Ingresar vehículo a taller MV Automotriz."
    )
elif horas_para_mantencion <= 30:
    st.warning(
        f"🟠 **ESTADO: Alerta Preventiva Próxima (Nivel A/B)**\n\n"
        f"Mantenimiento de aceite y filtros requerido en **{horas_para_mantencion} horas**. "
        f"Programar ingreso a taller MV Automotriz."
    )
else:
    st.success(
        f"🟢 **ESTADO: Operación Normal**\n\n"
        f"Faltan **{horas_para_mantencion} horas** para la próxima mantención programada de 250 hrs."
    )

st.progress(max(0.0, min(1.0, 1.0 - (horas_para_mantencion / UMBRAL_MANTENCION_A))))
st.caption(f"Vida útil restante para Mantención A: {horas_para_mantencion} horas")

st.markdown("---")

# --- BOTÓN DE GENERACIÓN DE REPORTE ---
if st.button("📋 Generar Reporte de Diagnóstico para Taller"):
    st.subheader("📄 Reporte Diagnóstico de Telemetría")
    
    reporte = {
        "Parámetro": [
            "Modelo de Vehículo",
            "Sensor Instalado",
            "Horas Totales de Motor (H_mot)",
            "Combustible Total Consumido",
            "Consumo Promedio Calculado",
            "Caudal Instantáneo de Prueba",
            "Próxima Mantención En",
            "Estado de Mantenimiento"
        ],
        "Valor": [
            "Renault Midlum",
            "Technoton DFM 250D S7 (BLE)",
            f"{horas_motor} hrs",
            f"{combustible_total_consumido:.1f} Litros",
            f"{consumo_promedio_por_hora:.2f} L/h_mot",
            f"{caudal_instantaneo:.1f} L/h",
            f"{horas_para_mantencion} hrs",
            "ALERTA PREVENTIVA" if horas_para_mantencion <= 30 else "NORMAL / OK"
        ]
    }
    
    df_reporte = pd.DataFrame(reporte)
    st.table(df_reporte)
    st.info("Reporte listo para exportar o adjuntar a la ficha técnica del taller MV Automotriz.")