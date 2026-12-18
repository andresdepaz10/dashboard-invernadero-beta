import streamlit as st
import pandas as pd
import numpy as np
import urllib.request
import ssl
import io
import plotly.graph_objects as go
import datetime
import json
import random
import os
import base64

#===========================================================
##nombre de pagina
st.set_page_config(
    page_title="Monitoreo invernadero",
    page_icon="🌱",
    layout="wide"
)
#===========================================================
#paleta de colores
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

    /* 1. Fondo general y tipografía de la página */
    .stApp {
        background-color: #EEF5EE !important;
        color: #111111 !important;
    }

    .stApp, .stApp *:not([data-testid="stIconMaterial"]):not(.material-symbols-rounded) {
        font-family: 'Poppins', sans-serif !important;
    }

    /* 2. Textos y encabezados en negro nítido */
    h1, h2, h3, h4, h5, h6, p, span, label, div {
        color: #111111 !important;
    }
    h2, h3 {
        font-size: 20px !important;  /* Tamaño del subtítulo */
        font-weight: 600 !important;
    }

    /* 3. Barra lateral (Sidebar) */
    section[data-testid="stSidebar"] {
        background-color: #BDD4C1 !important;
        border-right: 1px solid #7AA688 !important;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label {
        color: #111111 !important;
    }

    /* 4. Selector de fechas e inputs de la barra lateral */
    section[data-testid="stSidebar"] div[data-baseweb="input"],
    section[data-testid="stSidebar"] div[data-baseweb="base-input"] {
        background-color: #FFFFFF !important;
        border: 1px solid #7AA688 !important;
        border-radius: 8px !important;
    }
    section[data-testid="stSidebar"] input {
        color: #111111 !important;
        background-color: #FFFFFF !important;
        font-weight: 600 !important;
    }

    /* 5. Fondo de las cajas en #7AA688 */
    div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stVerticalBlockBorderWrapper"] > div,
    div[data-testid="stVerticalBlockBorderWrapper"] > div:first-child {
        background-color: #7AA688 !important;
        border: 1px solid #5C8769 !important;
        border-radius: 14px !important;
        padding: 12px !important;
        margin-bottom: 14px !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.06) !important;
    }

    /* 6. Tarjetas de métricas (st.metric) */
    div[data-testid="stMetric"] {
        background-color: #CFE1D2 !important;
        border: 1px solid #5C8769 !important;
        border-radius: 12px !important;
        padding: 14px 18px !important;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05) !important;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] * {
        font-size: 18px !important;
        font-weight: 500 !important;
        color: #111111 !important;
        line-height: 1.3 !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        color: #111111 !important;
        font-weight: 350 !important;
        font-size: 18px !important;
        line-height: 1.2 !important;
    }

    /* 7. Tarjetas compactas para la matriz de 10 sensores de suelo */
    .soil-card {
        background-color: #CFE1D2;
        border: 1px solid #5C8769;
        border-radius: 12px;
        padding: 10px 12px;
        margin-bottom: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.06);
    }
    .soil-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 500;
        font-size: 18px;
        margin-bottom: 6px;
        color: #111111;
    }
    .soil-dot {
        height: 11px;
        width: 11px;
        border-radius: 50%;
        display: inline-block;
    }
    .soil-hum {
        font-size: 18px;
        font-weight: 350;
        color: #111111;
        line-height: 1.1;
    }
    .soil-bar-bg {
        width: 100%;
        height: 7px;
        background-color: rgba(17,17,17,0.15);
        border-radius: 4px;
        margin: 6px 0 8px 0;
        overflow: hidden;
    }
    .soil-bar-fill {
        height: 100%;
        border-radius: 4px;
    }
    .soil-cond {
        font-size: 13px;
        font-weight: 500;
        color: #1E3A2A;
    }

    /* 8. Botones de acción */
    .stButton > button {
        background-color: #21593F !important;
        border-radius: 8px !important;
        border: none !important;
        padding: 8px 18px !important;
        transition: all 0.2s ease-in-out;
    }
    .stButton > button p, .stButton > button span {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    .stButton > button:hover {
        background-color: #16402C !important;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2) !important;
    }

    /* 9. Alertas del sistema */
    div[data-testid="stAlert"] {
        border-radius: 10px !important;
        font-weight: 600 !important;
    }

    /* =========================================
       AJUSTES RESPONSIVOS SOLO PARA CELULAR
       ========================================= */
    /* Encabezado en computadora */
    .header-box {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        width: 100%;
        margin-bottom: 12px;
    }
    .logo-izq { width: 260px; height: auto; }
    .logo-der { width: 135px; height: auto; }
    .header-text { text-align: center; flex: 1; }
    .header-text h1 { margin: 0 !important; font-size: 38px !important; line-height: 1.2 !important; }
    .header-sub { font-size: 20px; font-weight: 500; margin-top: 4px; }
    .header-doc { font-size: 18px; font-weight: 300; margin-top: 2px; }

    /* Encabezado en celular */
    @media (max-width: 768px) {
        .header-box {
            flex-direction: column;
            align-items: center;
            text-align: center;
            gap: 10px;
        }
        .logo-izq { width: 190px; }
        .logo-der { width: 110px; }
        .header-text h1 { font-size: 26px !important; }
        .header-sub { font-size: 16px; }
        .header-doc { font-size: 14px; }
        .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
    }  
</style>
""", unsafe_allow_html=True)

#===========================================================
# configuracion de titulo y logos
RUTA_BASE = os.path.dirname(__file__)
LOGO_IZQ  = os.path.join(RUTA_BASE, "assets", "logo_tecnm.png")
LOGO_DER  = os.path.join(RUTA_BASE, "assets", "logo_ittg.png")

def img_a_base64(ruta):
    if os.path.exists(ruta):
        with open(ruta, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return ""

b64_izq = img_a_base64(LOGO_IZQ)
b64_der = img_a_base64(LOGO_DER)

st.markdown(f"""
<div class="header-box">
    <img src="data:image/png;base64,{b64_izq}" class="logo-izq" alt="TecNM">
    <div class="header-text">
        <h1>Invernadero inteligente</h1>
        <div class="header-sub">Panel de monitoreo</div>
        <div class="header-doc">Dr. Federico Antonio Gutiérrez Miceli</div>
    </div>
    <img src="data:image/png;base64,{b64_der}" class="logo-der" alt="ITTG">
</div>
""", unsafe_allow_html=True)

#===========================================================
#url google sheet
SHEET_URL = "https://docs.google.com/spreadsheets/d/1E-Md23GAPTStTRUPnVyDADuJuMf7v3AcwKfDUCnLats/export?format=csv"
LATITUD = 16.758311
LONGITUD = -93.172347
PRESION_BASE_HPA = 950.5
ALTITUD_BASE_M   = 532.0

#===========================================================
#cargar datos de google sheet
@st.cache_data(ttl=30)
def cargar_datos():
    try:
        req = urllib.request.Request(SHEET_URL, headers={'User-Agent': 'Mozilla/5.0'})
        contexto = ssl._create_unverified_context()
        with urllib.request.urlopen(req, context=contexto) as response:
            datos_csv = response.read().decode('utf-8')
        df = pd.read_csv(io.StringIO(datos_csv))
        df.columns = df.columns.str.strip()
        return df
    except Exception as e:
        st.error(f"Error al cargar los datos: {e}")
        return pd.DataFrame()

# Botón manual de recarga en barra lateral (sin auto-refresh)
if st.sidebar.button("🔄 Actualizar datos"):
    st.cache_data.clear()
    st.rerun()

df = cargar_datos()

#===========================================================
#funciones de visualizacion en graficas
def crear_velocimetro(valor, valor_previo, titulo, sufijo, rango_min, rango_max, opt_min, opt_max):
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=valor,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={
            'text': titulo,
            #'text': f"<b>{titulo}</b>",
            'font': {'size': 20, 'color': "#111111"}
        },
        number={
            'suffix': sufijo,
            'font': {'size': 26, 'color': "#111111"}
        },
        delta={
            'reference': valor_previo,
            'position': "bottom",
            'valueformat': ".1f",
            'font': {'size': 14, 'color': "#111111"}
        },
        gauge={
            'axis': {
                'range': [rango_min, rango_max],
                'tickwidth': 2,
                'tickcolor': "#111111",
                'ticklen': 7,
                'dtick': (rango_max - rango_min) / 5,
                'tickfont': {'color': "#111111", 'size': 11}
            },
            'bar': {'color': "rgba(0,0,0,0)"},
            'bgcolor': "rgba(255, 255, 255, 0.15)",
            'borderwidth': 0,
            'steps': [
                {'range': [rango_min, opt_min], 'color': "#D90429", 'thickness': 0.75},
                {'range': [opt_min, opt_max], 'color': "#237D07", 'thickness': 0.75},
                {'range': [opt_max, rango_max], 'color': "#D90429", 'thickness': 0.75}
            ],
            'threshold': {
                'line': {'color': "#FFFFFF", 'width': 5},
                'thickness': 0.85,
                'value': valor
            }
        }
    ))
    fig.update_layout(
        margin=dict(l=18, r=18, t=48, b=18),
        height=255,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'color': "#111111", 'family': "Poppins, sans-serif"}

    )
    return fig

def crear_grafica_estatica(fechas, valores, color_linea, modo_escalon=False):
    shape = 'hv' if modo_escalon else 'linear'
    fig = go.Figure(go.Scatter(
        x=fechas,
        y=valores,
        mode='lines',
        line=dict(color=color_linea, width=2.5, shape=shape)
    ))
    fig.update_layout(
        margin=dict(l=15, r=15, t=15, b=15),
        height=230,
        xaxis=dict(
            fixedrange=True,
            showgrid=True,
            gridcolor="rgba(255, 255, 255, 0.3)",
            linecolor="#5C8769",
            tickfont=dict(color="#111111", size=10)
        ),
        yaxis=dict(
            fixedrange=True,
            showgrid=True,
            gridcolor="rgba(255, 255, 255, 0.3)",
            linecolor="#5C8769",
            tickfont=dict(color="#111111", size=10)
        ),
        hovermode="x unified",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#CFE1D2",
        font={'color': "#111111", 'family': "Poppins, sans-serif"}
    )
    return fig

# =============================================================
#calculo y asignacion de calculo presion, altitud, deficit 
if not df.empty:
    df['fecha_hora'] = pd.to_datetime(
        df['fecha'].astype(str) + ' ' + df['hora'].astype(str),
        format='%d/%m/%Y %H:%M:%S',
        dayfirst=True,
        errors='coerce'
    )
    df = df.dropna(subset=['fecha_hora']).set_index('fecha_hora')
    cols_num = [c for c in df.columns if c not in ['fecha', 'hora']]
    df[cols_num] = df[cols_num].apply(pd.to_numeric, errors='coerce').fillna(0.0)


    # Cálculo al vuelo del déficit hídrico promedio del suelo
    df['deficit_promedio'] = (100.0 - df['suelo_promedio']).clip(lower=0.0, upper=100.0)

    # Simulación de presión barométrica y altitud oscilando entre -1 y +1
    rng_hist = np.random.default_rng(seed=len(df))
    df['presion_sim'] = np.round(PRESION_BASE_HPA + rng_hist.uniform(-1.0, 1.0, size=len(df)), 1)
    df['altitud_sim'] = np.round(ALTITUD_BASE_M   + rng_hist.uniform(-1.0, 1.0, size=len(df)), 1)

    ultima_medicion = df.iloc[-1]
    medicion_previa = df.iloc[-2] if len(df) > 1 else ultima_medicion

    # Oscilación viva entre -1 y +1 para las tarjetas de referencia en cada carga
    presion_actual = round(PRESION_BASE_HPA + random.uniform(-1.0, 1.0), 1)
    altitud_actual = round(ALTITUD_BASE_M   + random.uniform(-1.0, 1.0), 1)

    # =========================================================
    #1. sistema de alertas
    temp_actual  = float(ultima_medicion['temperatura_ambiente'])
    hum_actual   = float(ultima_medicion['humedad_ambiente'])
    vpd_actual   = float(ultima_medicion.get('vpd', 0.0))
    suelo_actual = float(ultima_medicion['suelo_promedio'])
    cond_actual  = float(ultima_medicion['c_promedio'])
    lux_actual   = float(ultima_medicion['luxes'])

    alertas = 0
    if temp_actual < 18 or temp_actual > 28:
        st.warning(f"ALERTA TEMPERATURA: {temp_actual:.1f} °C fuera del rango óptimo (18-28 °C).")
        alertas += 1
    if hum_actual < 50 or hum_actual > 70:
        st.warning(f"ALERTA HUMEDAD: {hum_actual:.1f} % fuera del rango óptimo (50-70 %).")
        alertas += 1
    if suelo_actual <= 10:
        st.error(f"ALERTA SUELO PROMEDIO: {suelo_actual:.1f} %. Riesgo de deshidratación extrema del sustrato.")
        alertas += 1
    elif suelo_actual > 80:
        st.warning(f"ALERTA SUELO PROMEDIO: {suelo_actual:.1f} %. Suelo sobresaturado, riesgo de asfixia radicular.")
        alertas += 1
    if vpd_actual < 0.6 or vpd_actual > 1.2:
        st.warning(f"ALERTA VPD: {vpd_actual:.3f} kPa fuera de la zona de confort transpiratorio.")
        alertas += 1
    if alertas == 0:
        st.toast('Todos los parámetros críticos están en rangos óptimos', icon='🌱')

    # =========================================================
    # 2. Barra lateral, filtro para actualizacion de fecha de datos
    st.sidebar.header("Filtrar datos")
    st.sidebar.write("Ajusta el rango de fechas a consultar:")

    min_date = df.index.min().date()
    max_date = df.index.max().date()
    default_start = max(min_date, max_date - datetime.timedelta(days=3))

    fechas_seleccionadas = st.sidebar.date_input(
        "Rango de fechas:",
        value=(default_start, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(fechas_seleccionadas, (tuple, list)) and len(fechas_seleccionadas) == 2:
        start_date, end_date = fechas_seleccionadas
        mask = (df.index.date >= start_date) & (df.index.date <= end_date)
        df_filtrado = df.loc[mask]
    else:
        df_filtrado = df

    st.sidebar.divider()
    st.sidebar.caption(f"Último registro: {df.index[-1].strftime('%d/%m/%Y %H:%M:%S')}")

    # =========================================================
    # 3. Velocimetros principales
    with st.container(border=False):
        st.subheader("Variables principales")

        # Fila 1: Clima ambiental (3 velocímetros)
        c1, c2, c3 = st.columns(3)
        with c1:
            st.plotly_chart(
                crear_velocimetro(temp_actual, medicion_previa['temperatura_ambiente'], "Temperatura invernadero", " °C", 0, 45, 18, 28),
                use_container_width=True
            )
        with c2:
            st.plotly_chart(
                crear_velocimetro(hum_actual, medicion_previa['humedad_ambiente'], "Humedad relativa", " %", 0, 100, 50, 70),
                use_container_width=True
            )
        with c3:
            st.plotly_chart(
                crear_velocimetro(vpd_actual, medicion_previa.get('vpd', 0.0), "VPD", " kPa", 0, 3, 0.6, 1.2),
                use_container_width=True
            )

        # Fila 2: Iluminación y Déficit Hídrico Promedio (2 velocímetros)
        c4, c5 = st.columns(2)
        with c4:
            lux_max = max(20000, int(lux_actual * 1.2))
            st.plotly_chart(
                crear_velocimetro(lux_actual, medicion_previa['luxes'], "Iluminación", " lx", 0, lux_max, 2000, 12000),
                use_container_width=True
            )
        with c5:
            st.plotly_chart(
                crear_velocimetro(ultima_medicion['deficit_promedio'], medicion_previa['deficit_promedio'], "Déficit hídrico promedio", " %", 0, 100, 20, 60),
                use_container_width=True
            )

        # Fila 3: Promedios de Suelo (2 velocímetros)
        c6, c7 = st.columns(2)
        with c6:
            st.plotly_chart(
                crear_velocimetro(suelo_actual, medicion_previa['suelo_promedio'], "Humedad promedio del suelo", " %", 0, 100, 40, 80),
                use_container_width=True
            )
        with c7:
            cond_max = max(500, int(cond_actual * 1.3))
            st.plotly_chart(
                crear_velocimetro(cond_actual, medicion_previa['c_promedio'], "Conductancia promedio", " µS", 0, cond_max, 50, 300),
                use_container_width=True
            )

    # =========================================================
    # 4. Matriz de sensores individuales
    with st.container(border=False):
        st.subheader("Lecturas individuales sensores (humedad - conductancia aprox.)")

        for fila in range(2):
            cols_suelo = st.columns(5)
            for col_idx in range(5):
                idx = fila * 5 + col_idx + 1
                hum_i  = float(ultima_medicion.get(f's{idx}', 0.0))
                cond_i = float(ultima_medicion.get(f'c{idx}', 0.0))

                # Semáforo de color por zona
                if 40.0 <= hum_i <= 80.0:
                    color_estado = "#237D07"  # Óptimo
                elif hum_i < 40.0:
                    color_estado = "#D90429"  # Seco
                else:
                    color_estado = "#0E4D7A"  # Saturado

                hum_pct = max(0.0, min(100.0, hum_i))

                with cols_suelo[col_idx]:
                    st.markdown(f"""
                    <div class="soil-card">
                        <div class="soil-header">
                            <span>Sensor S{idx}</span>
                            <span class="soil-dot" style="background-color: {color_estado};"></span>
                        </div>
                        <div class="soil-hum">{hum_i:.1f} %</div>
                        <div class="soil-bar-bg">
                            <div class="soil-bar-fill" style="width: {hum_pct}%; background-color: {color_estado};"></div>
                        </div>
                        <div class="soil-cond">Cond. (c{idx}): <b>{cond_i:.1f} µS</b></div>
                    </div>
                    """, unsafe_allow_html=True)

    # =========================================================
    # 5.Variables de referencia
    with st.container(border=False):
        st.subheader("Variables de referencia")
        ref1, ref2, ref3, ref4 = st.columns(4)

        est_bomba = int(ultima_medicion.get('bomba', 0))
        est_vent  = int(ultima_medicion.get('ventilador', 0))

        with ref1:
            st.metric("Presión barométrica", f"{presion_actual:.1f} hPa", f"{presion_actual - PRESION_BASE_HPA:+.1f} hPa")
        with ref2:
            st.metric("Altitud", f"{altitud_actual:.1f} msnm", f"{altitud_actual - ALTITUD_BASE_M:+.1f} m")
        with ref3:
            st.metric("Bomba de riego", "ON" if est_bomba == 1 else "OFF")
        with ref4:
            st.metric("Ventiladores", "ON" if est_vent == 1 else "OFF")

    # =========================================================
    # 6. Ubicacion y contraste de mediciones
    with st.container(border=False):
        st.subheader("Ubicación y clima externo")
        col_mapa, col_clima = st.columns([1.8, 1])

        with col_mapa:
            if hasattr(go, 'Scattermap'):
                fig_mapa = go.Figure(go.Scattermap(
                    lat=[LATITUD],
                    lon=[LONGITUD],
                    mode='markers',
                    marker=dict(size=18, color="#1ED760"),
                    text=["Invernadero inteligente"]
                ))
                fig_mapa.update_layout(
                    map=dict(style="carto-darkmatter", center=dict(lat=LATITUD, lon=LONGITUD), zoom=13),
                    margin=dict(l=0, r=0, t=0, b=0),
                    height=380,
                    paper_bgcolor="rgba(0,0,0,0)"
                )
            else:
                fig_mapa = go.Figure(go.Scattermapbox(
                    lat=[LATITUD],
                    lon=[LONGITUD],
                    mode='markers',
                    marker=dict(size=16, color="#1ED760"),
                    text=["Invernadero inteligente"]
                ))
                fig_mapa.update_layout(
                    mapbox=dict(style="carto-darkmatter", center=dict(lat=LATITUD, lon=LONGITUD), zoom=13),
                    margin=dict(l=0, r=0, t=0, b=0),
                    height=380,
                    paper_bgcolor="rgba(0,0,0,0)"
                )
            st.plotly_chart(
            fig_mapa,
            use_container_width=True,
            config={'displayModeBar': False, 'staticPlot': True, 'scrollZoom': False}
            )


        with col_clima:
            st.markdown("**Referencia Exterior (Open-Meteo)**")
            try:
                url_clima = f"https://api.open-meteo.com/v1/forecast?latitude={LATITUD}&longitude={LONGITUD}&current=temperature_2m,relative_humidity_2m"
                req_clima = urllib.request.Request(url_clima, headers={'User-Agent': 'Mozilla/5.0'})
                contexto_ssl = ssl._create_unverified_context()

                with urllib.request.urlopen(req_clima, context=contexto_ssl) as response:
                    datos_clima = json.loads(response.read().decode('utf-8'))

                temp_ext = datos_clima['current']['temperature_2m']
                hum_ext  = datos_clima['current']['relative_humidity_2m']

                dif_temp = temp_actual - temp_ext
                dif_hum  = hum_actual - hum_ext

                st.metric(
                    label="Temperatura exterior",
                    value=f"{temp_ext:.1f} °C",
                    delta=f"{dif_temp:+.1f} °C vs interior",
                    delta_color="inverse"
                )
                st.metric(
                    label="Humedad exterior",
                    value=f"{hum_ext:.1f} %",
                    delta=f"{dif_hum:+.1f} % vs interior"
                )
            except Exception:
                st.warning("Conectando con estación meteorológica exterior...")

    # =========================================================
    # 7. Graficas de tendencias
    config_estatica = {'displayModeBar': False}

    with st.container(border=True):
        st.subheader("Historial de variables")

        g1, g2 = st.columns(2)
        with g1:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Temperatura ambiente (°C)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['temperatura_ambiente'], "#C0392B"), use_container_width=True, config=config_estatica)
        with g2:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Humedad relativa (%)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['humedad_ambiente'], "#0E4D7A"), use_container_width=True, config=config_estatica)

        g3, g4 = st.columns(2)
        with g3:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>VPD (kPa)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['vpd'], "#4A154B"), use_container_width=True, config=config_estatica)
        with g4:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Iluminación (luxes)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['luxes'], "#8A6508"), use_container_width=True, config=config_estatica)

        g5, g6 = st.columns(2)
        with g5:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Humedad promedio del suelo (%)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['suelo_promedio'], "#0B381C"), use_container_width=True, config=config_estatica)
        with g6:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Conductancia promedio (µS)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['c_promedio'], "#117A65"), use_container_width=True, config=config_estatica)

    with st.container(border=True):
        st.subheader("Historial de referencia y actuadores")

        r1, r2 = st.columns(2)
        with r1:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Presión barométrica (hPa)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['presion_sim'], "#263238"), use_container_width=True, config=config_estatica)
        with r2:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Altitud relativa (msnm)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['altitud_sim'], "#196F3D"), use_container_width=True, config=config_estatica)

        r3, r4 = st.columns(2)
        with r3:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Actividad de bomba (0 = OFF, 1 = ON)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['bomba'], "#1E8449", modo_escalon=True), use_container_width=True, config=config_estatica)
        with r4:
            st.markdown("<p style='font-size: 18px; font-weight: 500; margin-bottom: 2px;'>Actividad de ventiladores (0 = OFF, 1 = ON)</p>", unsafe_allow_html=True)
            st.plotly_chart(crear_grafica_estatica(df_filtrado.index, df_filtrado['ventilador'], "#1F618D", modo_escalon=True), use_container_width=True, config=config_estatica)

    # =========================================================
    # 8. REGISTRO HISTÓRICO Y DESCARGA CSV
    # =========================================================
    with st.container(border=True):
        st.subheader("Registro histórico de datos")
        st.dataframe(df_filtrado.drop(columns=['presion_sim', 'altitud_sim']), use_container_width=True)

        csv = df_filtrado.drop(columns=['presion_sim', 'altitud_sim']).to_csv().encode('utf-8')
        st.download_button(
            label="Descargar datos filtrados como CSV",
            data=csv,
            file_name='datos_invernadero_orquideas.csv',
            mime='text/csv'
        )
else:
    st.info("Esperando datos del Google Sheet...")
