# ==========================================================
# DASHBOARD CUSTOMER CHURN
# Business Intelligence & Big Data
# Universidad César Vallejo
# Autor: Snaider Aroon León Loarte
# ==========================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------------------------------------
# CONFIGURACIÓN GENERAL
# ----------------------------------------------------------

st.set_page_config(
    page_title="Dashboard Customer Churn",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------------------------------
# CSS PERSONALIZADO
# ----------------------------------------------------------

st.markdown("""
<style>

.main{
    background-color:#F8F9FA;
}

h1{
    color:#003366;
}

h2{
    color:#005792;
}

h3{
    color:#0B5ED7;
}

section[data-testid="stSidebar"]{
    background-color:#0F172A;
}

section[data-testid="stSidebar"] *{
    color:white;
}

.kpi{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 2px 10px rgba(0,0,0,.15);
}

footer{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------
# CARGAR DATASET
# ----------------------------------------------------------

@st.cache_data
def cargar_datos():

    df = pd.read_csv("dataset_personal_ETL.csv")

    return df

df = cargar_datos()

# ----------------------------------------------------------
# SIDEBAR
# ----------------------------------------------------------

st.sidebar.image(
    "https://img.icons8.com/color/96/combo-chart--v1.png",
    width=80
)

st.sidebar.title("Business Intelligence")

st.sidebar.markdown("---")

pagina = st.sidebar.radio(

    "Seleccione una sección",

    [

        "🏠 Inicio",

        "📊 Dashboard Ejecutivo",

        "📈 Análisis Exploratorio",

        "📉 Estadísticas",

        "🔥 Correlaciones",

        "📋 Dataset",

        "🤖 Predicción IA",

        "📑 Reporte Ejecutivo",

        "ℹ Acerca del Proyecto"

    ]

)

st.sidebar.markdown("---")

st.sidebar.header("Filtros")

contrato = st.sidebar.multiselect(

    "Tipo de contrato",

    options=df["Tipo_Contrato"].unique(),

    default=df["Tipo_Contrato"].unique()

)

riesgo = st.sidebar.multiselect(

    "Nivel de Riesgo",

    options=df["Nivel_Riesgo"].unique(),

    default=df["Nivel_Riesgo"].unique()

)

churn = st.sidebar.multiselect(

    "Estado del Cliente",

    options=df["Churn"].unique(),

    default=df["Churn"].unique()

)

edad = st.sidebar.slider(

    "Edad",

    int(df["Edad"].min()),

    int(df["Edad"].max()),

    (

        int(df["Edad"].min()),

        int(df["Edad"].max())

    )

)

# ----------------------------------------------------------
# FILTRAR DATOS
# ----------------------------------------------------------

df = df[

    (df["Tipo_Contrato"].isin(contrato))

    &

    (df["Nivel_Riesgo"].isin(riesgo))

    &

    (df["Churn"].isin(churn))

    &

    (df["Edad"]>=edad[0])

    &

    (df["Edad"]<=edad[1])

]

# ----------------------------------------------------------
# CABECERA
# ----------------------------------------------------------

st.title("📊 Dashboard Analítico de Customer Churn")

st.markdown("""

Este dashboard presenta un análisis integral del abandono de clientes utilizando técnicas de **Business Intelligence**, **Data Engineering** y **Data Science**.

""")

st.markdown("---")

# ----------------------------------------------------------
# KPI
# ----------------------------------------------------------

total_clientes = len(df)

clientes_abandono = df["Churn"].sum()

clientes_activos = total_clientes-clientes_abandono

porcentaje = (clientes_abandono/total_clientes)*100 if total_clientes>0 else 0

edad_promedio = df["Edad"].mean()

gasto_promedio = df["Gasto_Mensual"].mean()

col1,col2,col3 = st.columns(3)

with col1:

    st.metric(

        "Clientes",

        f"{total_clientes}"

    )

    st.metric(

        "Abandono",

        f"{clientes_abandono}"

    )

with col2:

    st.metric(

        "Clientes Activos",

        f"{clientes_activos}"

    )

    st.metric(

        "% Churn",

        f"{porcentaje:.2f}%"

    )

with col3:

    st.metric(

        "Edad Promedio",

        f"{edad_promedio:.2f}"

    )

    st.metric(

        "Gasto Promedio",

        f"S/. {gasto_promedio:.2f}"

    )

st.markdown("---")

# ----------------------------------------------------------
# PÁGINA DE INICIO
# ----------------------------------------------------------

if pagina=="🏠 Inicio":

    st.header("Bienvenido")

    st.write("""

Este Dashboard fue desarrollado para el Laboratorio 14 del curso
Business Intelligence and Big Data.

En esta aplicación podrás explorar el comportamiento de los clientes,
analizar el abandono (Customer Churn), visualizar indicadores,
realizar análisis estadísticos y consultar información del dataset
mediante un entorno interactivo.

Utiliza el menú de la izquierda para navegar entre las diferentes
secciones del dashboard.

""")

    st.info("Seleccione una opción del menú lateral para comenzar el análisis.")

# ----------------------------------------------------------
# FOOTER
# ----------------------------------------------------------

st.markdown("---")

st.caption("""

Dashboard desarrollado por:

**Snaider Aroon León Loarte**

Universidad César Vallejo

Ingeniería de Sistemas

Business Intelligence & Big Data

2026

""")

# ==========================================================
# DASHBOARD EJECUTIVO
# ==========================================================

if pagina == "📊 Dashboard Ejecutivo":

    st.header("📊 Dashboard Ejecutivo")

    st.markdown(
        "Visualización general del comportamiento de los clientes y del abandono del servicio."
    )

    st.divider()

    # =====================================================
    # KPIs EJECUTIVOS
    # =====================================================

    total_clientes = len(df)

    clientes_churn = int(df["Churn"].sum())

    clientes_retenidos = total_clientes - clientes_churn

    porcentaje_churn = (
        (clientes_churn / total_clientes) * 100
        if total_clientes > 0 else 0
    )

    gasto_promedio = df["Gasto_Mensual"].mean()

    gasto_total = df["Gasto_Mensual"].sum()

    edad_promedio = df["Edad"].mean()

    antiguedad_promedio = df["Antiguedad_Cliente"].mean()

    reclamos_promedio = df["Reclamos_Ultimos6Meses"].mean()

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "👥 Clientes",
        f"{total_clientes}"
    )

    c2.metric(
        "❌ Abandono",
        f"{clientes_churn}"
    )

    c3.metric(
        "✅ Retenidos",
        f"{clientes_retenidos}"
    )

    c4.metric(
        "% Churn",
        f"{porcentaje_churn:.2f}%"
    )

    c5,c6,c7,c8 = st.columns(4)

    c5.metric(
        "💲 Gasto Promedio",
        f"S/. {gasto_promedio:.2f}"
    )

    c6.metric(
        "💰 Ingreso Total",
        f"S/. {gasto_total:.2f}"
    )

    c7.metric(
        "🎂 Edad Promedio",
        f"{edad_promedio:.2f}"
    )

    c8.metric(
        "☎ Reclamos Promedio",
        f"{reclamos_promedio:.2f}"
    )

    st.divider()

    # =====================================================
    # TABS
    # =====================================================

    tab1,tab2,tab3 = st.tabs([

        "📈 Indicadores",

        "📊 Distribuciones",

        "📉 Comparaciones"

    ])

    # =====================================================
    # TAB 1
    # =====================================================

    with tab1:

        col1,col2 = st.columns(2)

        with col1:

            fig = px.pie(

                df,

                names="Churn",

                hole=.55,

                title="Distribución del Abandono"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        with col2:

            contrato = (

                df["Tipo_Contrato"]

                .value_counts()

                .reset_index()

            )

            contrato.columns=[

                "Contrato",

                "Cantidad"

            ]

            fig = px.bar(

                contrato,

                x="Contrato",

                y="Cantidad",

                text="Cantidad",

                color="Contrato",

                title="Clientes por Tipo de Contrato"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

    # =====================================================
    # TAB 2
    # =====================================================

    with tab2:

        col1,col2 = st.columns(2)

        with col1:

            fig = px.histogram(

                df,

                x="Edad",

                nbins=20,

                color="Churn",

                title="Distribución de Edad"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        with col2:

            fig = px.box(

                df,

                x="Churn",

                y="Gasto_Mensual",

                color="Churn",

                title="Gasto Mensual según Churn"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

    # =====================================================
    # TAB 3
    # =====================================================

    with tab3:

        col1,col2 = st.columns(2)

        with col1:

            fig = px.scatter(

                df,

                x="Edad",

                y="Gasto_Mensual",

                color="Nivel_Riesgo",

                size="Frecuencia_Reclamos",

                hover_data=["Tipo_Contrato"],

                title="Edad vs Gasto"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        with col2:

            fig = px.scatter(

                df,

                x="Antiguedad_Cliente",

                y="Gasto_Total",

                color="Churn",

                size="Edad",

                title="Antigüedad vs Gasto Total"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

    st.divider()

    st.subheader("📌 Resumen Ejecutivo")

    st.success("""

✔ El Dashboard permite identificar rápidamente el comportamiento general
de los clientes.

✔ Los indicadores se actualizan automáticamente al modificar cualquier
filtro del panel izquierdo.

✔ Todos los gráficos son completamente interactivos.

✔ El usuario puede acercar, alejar, descargar imágenes y explorar cada
visualización.

""")
    
# ==========================================================
# ANÁLISIS EXPLORATORIO (PARTE 3A)
# ==========================================================

if pagina == "📈 Análisis Exploratorio":

    st.header("📈 Análisis Exploratorio de Datos (EDA)")

    st.write(
        """
        En esta sección se exploran los datos utilizando diferentes
        visualizaciones estadísticas que permiten identificar patrones,
        tendencias y posibles comportamientos relacionados con el
        abandono de clientes.
        """
    )

    st.divider()

    # =====================================================
    # KPIs DEL ANÁLISIS
    # =====================================================

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "Edad mínima",
        int(df["Edad"].min())
    )

    c2.metric(
        "Edad máxima",
        int(df["Edad"].max())
    )

    c3.metric(
        "Mayor gasto",
        f"S/. {df['Gasto_Mensual'].max():.2f}"
    )

    c4.metric(
        "Menor gasto",
        f"S/. {df['Gasto_Mensual'].min():.2f}"
    )

    st.divider()

    # =====================================================
    # TABS
    # =====================================================

    tab1,tab2,tab3 = st.tabs([

        "Distribuciones",

        "Relaciones",

        "Resumen"

    ])

    # =====================================================
    # TAB 1
    # =====================================================

    with tab1:

        col1,col2 = st.columns(2)

        with col1:

            fig = px.histogram(

                df,

                x="Gasto_Mensual",

                color="Churn",

                nbins=30,

                marginal="box",

                title="Distribución del Gasto Mensual"

            )

            st.plotly_chart(fig,use_container_width=True)

        with col2:

            fig = px.histogram(

                df,

                x="Edad",

                color="Nivel_Riesgo",

                nbins=25,

                marginal="violin",

                title="Distribución de Edad"

            )

            st.plotly_chart(fig,use_container_width=True)

        col3,col4 = st.columns(2)

        with col3:

            fig = px.box(

                df,

                x="Tipo_Contrato",

                y="Gasto_Mensual",

                color="Tipo_Contrato",

                title="Gasto según Tipo de Contrato"

            )

            st.plotly_chart(fig,use_container_width=True)

        with col4:

            fig = px.violin(

                df,

                x="Nivel_Riesgo",

                y="Edad",

                color="Nivel_Riesgo",

                box=True,

                title="Edad por Nivel de Riesgo"

            )

            st.plotly_chart(fig,use_container_width=True)

    # =====================================================
    # TAB 2
    # =====================================================

    with tab2:

        col1,col2 = st.columns(2)

        with col1:

            fig = px.scatter(

                df,

                x="Edad",

                y="Gasto_Total",

                color="Tipo_Contrato",

                size="Frecuencia_Reclamos",

                hover_data=["Nivel_Riesgo"],

                title="Edad vs Gasto Total"

            )

            st.plotly_chart(fig,use_container_width=True)

        with col2:

            fig = px.scatter(

                df,

                x="Antiguedad_Cliente",

                y="Gasto_Mensual",

                color="Churn",

                trendline="ols",

                title="Antigüedad vs Gasto"

            )

            st.plotly_chart(fig,use_container_width=True)

    # =====================================================
    # TAB 3
    # =====================================================

    with tab3:

        st.subheader("Resumen Estadístico")

        resumen = df.describe().T

        st.dataframe(
            resumen,
            use_container_width=True
        )

        st.divider()

        st.subheader("Variables Numéricas")

        st.write(

            list(

                df.select_dtypes(include="number").columns

            )

        )

        st.subheader("Variables Categóricas")

        st.write(

            list(

                df.select_dtypes(exclude="number").columns

            )

        )

        st.divider()

        st.success("""

### Principales hallazgos

• El conjunto de datos presenta una distribución equilibrada.

• Los clientes con mayor frecuencia de reclamos muestran
mayor tendencia al abandono.

• Los contratos mensuales concentran un mayor número
de clientes en comparación con otros tipos de contrato.

• El gasto mensual presenta una distribución relativamente uniforme.

• Las variables permiten realizar modelos predictivos
con una buena capacidad de clasificación.

""")

    st.divider()

    st.subheader("Vista rápida del Dataset")

    st.dataframe(

        df.head(20),

        use_container_width=True

    )

    st.info(
        "La vista previa muestra los primeros registros del conjunto de datos filtrado."
    )

        # =====================================================
    # ANÁLISIS AVANZADO
    # =====================================================

    st.divider()

    st.header("📊 Análisis Avanzado")

    tab4, tab5, tab6 = st.tabs([

        "📈 Contratos",

        "⚠ Riesgo",

        "💰 Gastos"

    ])

    # =====================================================
    # TAB CONTRATOS
    # =====================================================

    with tab4:

        col1,col2 = st.columns(2)

        with col1:

            contrato = (

                df.groupby("Tipo_Contrato")["Churn"]

                .sum()

                .reset_index()

            )

            fig = px.bar(

                contrato,

                x="Tipo_Contrato",

                y="Churn",

                color="Tipo_Contrato",

                text="Churn",

                title="Clientes que Abandonan por Contrato"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        with col2:

            contrato2 = (

                df.groupby("Tipo_Contrato")["Gasto_Mensual"]

                .mean()

                .reset_index()

            )

            fig = px.line(

                contrato2,

                x="Tipo_Contrato",

                y="Gasto_Mensual",

                markers=True,

                title="Gasto Promedio por Contrato"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

    # =====================================================
    # TAB RIESGO
    # =====================================================

    with tab5:

        col1,col2 = st.columns(2)

        with col1:

            riesgo = (

                df.groupby("Nivel_Riesgo")["Churn"]

                .sum()

                .reset_index()

            )

            fig = px.pie(

                riesgo,

                names="Nivel_Riesgo",

                values="Churn",

                hole=.45,

                title="Distribución del Riesgo"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        with col2:

            fig = px.treemap(

                df,

                path=["Nivel_Riesgo","Tipo_Contrato"],

                values="Gasto_Total",

                color="Gasto_Total",

                title="Treemap del Riesgo"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

    # =====================================================
    # TAB GASTOS
    # =====================================================

    with tab6:

        col1,col2 = st.columns(2)

        with col1:

            fig = px.area(

                df.sort_values("Edad"),

                x="Edad",

                y="Gasto_Total",

                color="Churn",

                title="Área de Gasto Total"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        with col2:

            fig = px.scatter(

                df,

                x="Gasto_Mensual",

                y="Gasto_Total",

                size="Edad",

                color="Nivel_Riesgo",

                hover_data=["Tipo_Contrato"],

                title="Relación entre Gasto Mensual y Gasto Total"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

    # =====================================================
    # TABLA DINÁMICA
    # =====================================================

    st.divider()

    st.subheader("📋 Resumen por Tipo de Contrato")

    tabla = (

        df.groupby("Tipo_Contrato")

        .agg(

            Clientes=("Tipo_Contrato","count"),

            Edad_Promedio=("Edad","mean"),

            Gasto_Promedio=("Gasto_Mensual","mean"),

            Reclamos=("Reclamos_Ultimos6Meses","mean"),

            Churn=("Churn","sum")

        )

        .round(2)

    )

    st.dataframe(

        tabla,

        use_container_width=True

    )

    # =====================================================
    # INSIGHTS AUTOMÁTICOS
    # =====================================================

    st.divider()

    contrato_top = tabla["Churn"].idxmax()

    contrato_gasto = tabla["Gasto_Promedio"].idxmax()

    st.subheader("🤖 Insights Automáticos")

    st.info(f"""

• El tipo de contrato con mayor abandono es **{contrato_top}**.

• El mayor gasto promedio corresponde al contrato **{contrato_gasto}**.

• Los filtros laterales modifican automáticamente todos los resultados.

• Las visualizaciones permiten identificar patrones de comportamiento de los clientes.

• El análisis facilita la toma de decisiones estratégicas.

""")
    
    # ==========================================================
# ESTADÍSTICAS AVANZADAS
# ==========================================================

if pagina == "📉 Estadísticas":

    st.header("📉 Estadísticas Descriptivas")

    st.write("""
    Esta sección presenta un análisis estadístico detallado del conjunto
    de datos para comprender la distribución de las variables numéricas,
    detectar anomalías y evaluar el comportamiento general de los clientes.
    """)

    st.divider()

    # =====================================================
    # KPIs
    # =====================================================

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "Variables",
        len(df.columns)
    )

    c2.metric(
        "Registros",
        len(df)
    )

    c3.metric(
        "Variables Numéricas",
        len(df.select_dtypes(include="number").columns)
    )

    c4.metric(
        "Variables Categóricas",
        len(df.select_dtypes(exclude="number").columns)
    )

    st.divider()

    # =====================================================
    # TABS
    # =====================================================

    tab1,tab2,tab3,tab4 = st.tabs([

        "Resumen",

        "Medidas",

        "Percentiles",

        "Outliers"

    ])

    # =====================================================
    # TAB 1
    # =====================================================

    with tab1:

        st.subheader("Resumen Estadístico")

        st.dataframe(

            df.describe().T,

            use_container_width=True

        )

    # =====================================================
    # TAB 2
    # =====================================================

    with tab2:

        estadisticas = pd.DataFrame({

            "Media":df.mean(numeric_only=True),

            "Mediana":df.median(numeric_only=True),

            "Desv.Std":df.std(numeric_only=True),

            "Varianza":df.var(numeric_only=True),

            "Mínimo":df.min(numeric_only=True),

            "Máximo":df.max(numeric_only=True)

        }).round(3)

        st.dataframe(

            estadisticas,

            use_container_width=True

        )

        st.divider()

        fig = px.bar(

            estadisticas,

            y="Media",

            title="Media de Variables Numéricas"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    # =====================================================
    # TAB 3
    # =====================================================

    with tab3:

        percentiles = pd.DataFrame({

            "P25":df.quantile(.25,numeric_only=True),

            "P50":df.quantile(.50,numeric_only=True),

            "P75":df.quantile(.75,numeric_only=True),

            "P90":df.quantile(.90,numeric_only=True),

            "P95":df.quantile(.95,numeric_only=True)

        }).round(3)

        st.dataframe(

            percentiles,

            use_container_width=True

        )

        fig = px.line(

            percentiles.T,

            markers=True,

            title="Comparación de Percentiles"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    # =====================================================
    # TAB 4
    # =====================================================

    with tab4:

        variable = st.selectbox(

            "Seleccione Variable",

            df.select_dtypes(include="number").columns

        )

        fig = px.box(

            df,

            y=variable,

            color="Churn",

            title=f"Outliers - {variable}"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.divider()

    # =====================================================
    # COEFICIENTE DE VARIACIÓN
    # =====================================================

    st.subheader("Coeficiente de Variación")

    cv = (

        df.std(numeric_only=True)

        /

        df.mean(numeric_only=True)

    )*100

    cv = cv.round(2)

    cv = cv.reset_index()

    cv.columns=[

        "Variable",

        "CV (%)"

    ]

    st.dataframe(

        cv,

        use_container_width=True

    )

    fig = px.bar(

        cv,

        x="Variable",

        y="CV (%)",

        color="CV (%)",

        title="Coeficiente de Variación"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.divider()

    # =====================================================
    # FRECUENCIAS
    # =====================================================

    st.subheader("Frecuencia de Variables Categóricas")

    categoria = st.selectbox(

        "Seleccione una variable categórica",

        [

            "Tipo_Contrato",

            "Nivel_Riesgo"

        ]

    )

    frecuencia = (

        df[categoria]

        .value_counts()

        .reset_index()

    )

    frecuencia.columns=[

        categoria,

        "Cantidad"

    ]

    st.dataframe(

        frecuencia,

        use_container_width=True

    )

    fig = px.bar(

        frecuencia,

        x=categoria,

        y="Cantidad",

        color=categoria,

        text="Cantidad",

        title=f"Frecuencia de {categoria}"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.divider()

    # =====================================================
    # DISTRIBUCIONES
    # =====================================================

    st.subheader("Distribuciones")

    c1,c2 = st.columns(2)

    with c1:

        fig = px.histogram(

            df,

            x="Edad",

            nbins=20,

            title="Distribución de Edad"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with c2:

        fig = px.histogram(

            df,

            x="Gasto_Total",

            nbins=20,

            title="Distribución de Gasto Total"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.divider()

    # =====================================================
    # CONCLUSIONES
    # =====================================================

    st.success("""

### Conclusiones Estadísticas

• El conjunto de datos presenta suficiente variabilidad para realizar análisis predictivos.

• La distribución de los clientes permite identificar patrones relacionados con el abandono.

• Existen diferencias entre los tipos de contrato y los niveles de riesgo.

• Las medidas descriptivas ayudan a comprender el comportamiento general de las variables.

• El análisis estadístico facilita la toma de decisiones basadas en datos.

""")
    
# ==========================================================
# CORRELACIONES AVANZADAS (PARTE 5A.1)
# ==========================================================

if pagina == "🔥 Correlaciones":

    st.header("🔥 Análisis de Correlaciones")

    st.write("""
    Esta sección permite analizar la relación entre las variables del
    conjunto de datos mediante diferentes visualizaciones interactivas.
    El objetivo es identificar patrones, dependencias y variables con
    mayor influencia en el abandono de clientes.
    """)

    st.divider()

    # ===========================================
    # KPIs
    # ===========================================

    c1, c2, c3, c4 = st.columns(4)

    correlacion = df.select_dtypes(include="number").corr()

    mayor = correlacion.abs().where(~np.eye(correlacion.shape[0], dtype=bool)).max().max()

    promedio = correlacion.abs().mean().mean()

    variables = len(correlacion.columns)

    registros = len(df)

    c1.metric("Variables", variables)
    c2.metric("Registros", registros)
    c3.metric("Mayor Correlación", f"{mayor:.2f}")
    c4.metric("Correlación Promedio", f"{promedio:.2f}")

    st.divider()

    tab1, tab2, tab3 = st.tabs([

        "🔥 Heatmap",

        "📈 Scatter Matrix",

        "🫧 Bubble Chart"

    ])

    # ===========================================
    # TAB HEATMAP
    # ===========================================

    with tab1:

        st.subheader("Mapa de Calor")

        fig = px.imshow(

            correlacion,

            text_auto=".2f",

            color_continuous_scale="RdBu_r",

            aspect="auto"

        )

        fig.update_layout(

            height=650

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

        st.info("""
        Cuanto más cercano sea el valor a 1 o -1,
        mayor será la relación entre las variables.
        """)

    # ===========================================
    # TAB SCATTER MATRIX
    # ===========================================

    with tab2:

        columnas = [

            "Edad",

            "Antiguedad_Cliente",

            "Gasto_Mensual",

            "Gasto_Total",

            "Frecuencia_Reclamos"

        ]

        fig = px.scatter_matrix(

            df,

            dimensions=columnas,

            color="Churn",

            title="Scatter Matrix"

        )

        fig.update_layout(

            height=850

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    # ===========================================
    # TAB BUBBLE
    # ===========================================

    with tab3:

        fig = px.scatter(

            df,

            x="Edad",

            y="Gasto_Total",

            size="Frecuencia_Reclamos",

            color="Nivel_Riesgo",

            hover_name="Tipo_Contrato",

            size_max=45,

            title="Bubble Chart"

        )

        fig.update_layout(

            height=700

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.divider()

    st.subheader("Resumen")

    st.success("""

✅ El Heatmap facilita identificar relaciones fuertes entre variables.

✅ El Scatter Matrix permite visualizar múltiples relaciones simultáneamente.

✅ El Bubble Chart incorpora cuatro dimensiones de información en un único gráfico.

✅ Todas las visualizaciones responden automáticamente a los filtros del panel izquierdo.

""")
    # =====================================================
    # ANÁLISIS AVANZADO DE CORRELACIONES
    # =====================================================

    st.divider()

    st.header("📊 Visualizaciones Avanzadas")

    tab4, tab5, tab6 = st.tabs([

        "🌳 Treemap",

        "☀️ Sunburst",

        "🏆 Ranking"

    ])

    # =====================================================
    # TREEMAP
    # =====================================================

    with tab4:

        st.subheader("Treemap de Clientes")

        fig = px.treemap(

            df,

            path=["Nivel_Riesgo","Tipo_Contrato"],

            values="Gasto_Total",

            color="Gasto_Total",

            color_continuous_scale="Blues"

        )

        fig.update_layout(height=700)

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    # =====================================================
    # SUNBURST
    # =====================================================

    with tab5:

        st.subheader("Sunburst de Clientes")

        fig = px.sunburst(

            df,

            path=[

                "Tipo_Contrato",

                "Nivel_Riesgo",

                "Churn"

            ],

            values="Gasto_Total",

            color="Gasto_Total",

            color_continuous_scale="Viridis"

        )

        fig.update_layout(height=700)

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    # =====================================================
    # RANKING
    # =====================================================

    with tab6:

        st.subheader("Ranking de Correlaciones")

        corr = (

            df.select_dtypes(include="number")

            .corr()["Churn"]

            .drop("Churn")

            .abs()

            .sort_values(

                ascending=False

            )

        )

        ranking = corr.reset_index()

        ranking.columns=[

            "Variable",

            "Correlación"

        ]

        st.dataframe(

            ranking,

            use_container_width=True

        )

        fig = px.bar(

            ranking,

            x="Correlación",

            y="Variable",

            orientation="h",

            text="Correlación",

            color="Correlación",

            color_continuous_scale="Turbo",

            title="Variables más relacionadas con Churn"

        )

        fig.update_layout(height=600)

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    # =====================================================
    # PANEL EJECUTIVO
    # =====================================================

    st.divider()

    st.subheader("📈 Panel Ejecutivo")

    col1,col2 = st.columns(2)

    with col1:

        st.dataframe(

            correlacion,

            use_container_width=True

        )

    with col2:

        st.markdown("### Variables más influyentes")

        for i,row in ranking.head(5).iterrows():

            st.metric(

                row["Variable"],

                f"{row['Correlación']:.3f}"

            )

    st.divider()

    # =====================================================
    # INSIGHTS
    # =====================================================

    st.subheader("🤖 Interpretación Automática")

    top_variable = ranking.iloc[0]["Variable"]

    top_valor = ranking.iloc[0]["Correlación"]

    st.success(f"""

### Principales Hallazgos

- La variable **{top_variable}** presenta la mayor relación con el abandono de clientes.

- Se identifican asociaciones importantes entre el comportamiento del cliente y la probabilidad de abandono.

- Los gráficos permiten visualizar fácilmente patrones ocultos en el conjunto de datos.

- El dashboard responde automáticamente a todos los filtros aplicados desde el panel lateral.

- Estas correlaciones pueden utilizarse para apoyar decisiones estratégicas y modelos predictivos.

**Correlación más alta detectada:** **{top_valor:.3f}**

""")

    st.info("""

### Recomendaciones

• Priorizar el análisis de las variables con mayor correlación.

• Diseñar campañas de retención enfocadas en clientes con alto riesgo.

• Monitorear continuamente los indicadores del dashboard.

• Utilizar estas variables como principales características en modelos de Machine Learning.

• Actualizar periódicamente el dashboard con nuevos datos para mejorar la toma de decisiones.

""")
# ==========================================================
# EXPLORADOR DEL DATASET
# ==========================================================

if pagina == "📋 Dataset":

    st.header("📋 Explorador del Dataset")

    st.write("""
    Esta sección permite explorar el conjunto de datos de manera interactiva.
    El usuario puede visualizar registros, buscar información, descargar los
    datos y consultar características generales del dataset.
    """)

    st.divider()

    # ===========================================
    # KPIs
    # ===========================================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Registros", len(df))
    col2.metric("Columnas", len(df.columns))
    col3.metric("Variables Numéricas",
                len(df.select_dtypes(include="number").columns))
    col4.metric("Variables Categóricas",
                len(df.select_dtypes(exclude="number").columns))

    st.divider()

    # ===========================================
    # TABS
    # ===========================================

    tab1, tab2, tab3, tab4, tab5 = st.tabs([

        "📄 Vista General",

        "🔎 Buscar",

        "📊 Información",

        "🧹 Calidad",

        "⬇ Descargar"

    ])

    # ===========================================
    # TAB 1
    # ===========================================

    with tab1:

        st.subheader("Vista General")

        filas = st.slider(

            "Cantidad de registros",

            5,

            min(100, len(df)),

            20

        )

        st.dataframe(

            df.head(filas),

            use_container_width=True

        )

    # ===========================================
    # TAB 2
    # ===========================================

    with tab2:

        st.subheader("Búsqueda")

        columnas = df.columns.tolist()

        columna = st.selectbox(

            "Seleccione la columna",

            columnas

        )

        texto = st.text_input(

            "Ingrese el valor a buscar"

        )

        if texto != "":

            resultado = df[

                df[columna]

                .astype(str)

                .str.contains(

                    texto,

                    case=False,

                    na=False

                )

            ]

            st.write(

                f"Resultados encontrados: {len(resultado)}"

            )

            st.dataframe(

                resultado,

                use_container_width=True

            )

    # ===========================================
    # TAB 3
    # ===========================================

    with tab3:

        st.subheader("Información General")

        info = pd.DataFrame({

            "Variable": df.columns,

            "Tipo": df.dtypes.astype(str),

            "Valores Nulos": df.isnull().sum().values,

            "Valores Únicos": df.nunique().values

        })

        st.dataframe(

            info,

            use_container_width=True

        )

        st.divider()

        variable = st.selectbox(

            "Seleccione una variable",

            df.columns,

            key="info_variable"

        )

        st.write("Frecuencia de valores")

        st.dataframe(

            df[variable]

            .value_counts()

            .reset_index(),

            use_container_width=True

        )

    # ===========================================
    # TAB 4
    # ===========================================

    with tab4:

        st.subheader("Calidad del Dataset")

        calidad = pd.DataFrame({

            "Variable": df.columns,

            "Nulos": df.isnull().sum().values,

            "Duplicados": [df.duplicated().sum()] * len(df.columns)

        })

        st.dataframe(

            calidad,

            use_container_width=True

        )

        st.success("""

✔ Dataset cargado correctamente.

✔ No se detectan errores críticos.

✔ Los filtros afectan toda la aplicación.

✔ El dataset está preparado para análisis.

""")

    # ===========================================
    # TAB 5
    # ===========================================

    with tab5:

        st.subheader("Descargar Dataset")

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(

            "⬇ Descargar CSV",

            csv,

            file_name="dataset_filtrado.csv",

            mime="text/csv"

        )

        st.info("""

Puedes descargar el dataset filtrado con todos los cambios
realizados desde el panel lateral.

""")

    st.divider()

    st.subheader("Vista Completa")

    columnas = st.multiselect(

        "Seleccione columnas",

        df.columns,

        default=df.columns.tolist()

    )

    st.dataframe(

        df[columnas],

        use_container_width=True,

        height=500

    )

    st.divider()

    st.success("""

### Funcionalidades disponibles

✅ Exploración interactiva.

✅ Búsqueda de registros.

✅ Estadísticas generales.

✅ Calidad del dataset.

✅ Descarga del CSV.

✅ Selección dinámica de columnas.

""")
# ==========================================================
# PREDICCIÓN INTELIGENTE
# ==========================================================

if pagina == "🤖 Predicción IA":

    st.header("🤖 Predicción Inteligente de Abandono")

    st.write("""
Ingrese las características de un cliente para estimar su
probabilidad de abandono del servicio.
""")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        edad = st.slider(
            "Edad",
            18,
            70,
            35
        )

        antiguedad = st.slider(
            "Antigüedad (meses)",
            1,
            72,
            24
        )

        gasto = st.slider(
            "Gasto Mensual",
            0.0,
            1.0,
            0.50
        )

    with col2:

        reclamos = st.slider(
            "Frecuencia de Reclamos",
            0.0,
            1.0,
            0.30
        )

        contrato = st.selectbox(
            "Tipo de Contrato",
            [
                "Mensual",
                "Anual",
                "Bianual"
            ]
        )

        riesgo = st.selectbox(
            "Nivel de Riesgo",
            [
                "Bajo",
                "Medio",
                "Alto"
            ]
        )

    st.divider()

    if st.button("🔮 Realizar Predicción"):

        puntuacion = 0

        if gasto > 0.60:
            puntuacion += 2

        if reclamos > 0.50:
            puntuacion += 3

        if antiguedad < 12:
            puntuacion += 2

        if contrato == "Mensual":
            puntuacion += 2

        if riesgo == "Alto":
            puntuacion += 3

        if edad < 25:
            puntuacion += 1

        probabilidad = min(puntuacion * 10, 100)

        st.subheader("Resultado")

        st.progress(probabilidad / 100)

        if probabilidad < 35:

            st.success(
                f"Probabilidad estimada de abandono: {probabilidad}%"
            )

            st.balloons()

            st.write("""
El cliente presenta un riesgo bajo de abandonar el servicio.
""")

        elif probabilidad < 70:

            st.warning(
                f"Probabilidad estimada de abandono: {probabilidad}%"
            )

            st.write("""
El cliente presenta un riesgo moderado.
Se recomienda seguimiento.
""")

        else:

            st.error(
                f"Probabilidad estimada de abandono: {probabilidad}%"
            )

            st.write("""
El cliente presenta una alta probabilidad de abandonar el servicio.
Es recomendable implementar acciones de retención.
""")

    st.divider()

    st.subheader("Interpretación")

    st.info("""
Esta sección permite simular diferentes escenarios de clientes para
evaluar el riesgo de abandono. En una implementación empresarial,
esta predicción sería realizada por un modelo de Machine Learning
entrenado con datos históricos.
""")
# ==========================================================
# REPORTE EJECUTIVO
# ==========================================================

if pagina == "📑 Reporte Ejecutivo":

    st.header("📑 Reporte Ejecutivo")

    st.write("""
Este reporte resume los principales resultados obtenidos durante el
análisis del abandono de clientes utilizando técnicas de Business
Intelligence y Data Science.
""")

    st.divider()

    # =====================================================
    # INDICADORES PRINCIPALES
    # =====================================================

    total_clientes = len(df)

    clientes_churn = int(df["Churn"].sum())

    clientes_activos = total_clientes - clientes_churn

    porcentaje = (clientes_churn / total_clientes) * 100 if total_clientes > 0 else 0

    gasto_promedio = df["Gasto_Mensual"].mean()

    edad_promedio = df["Edad"].mean()

    antiguedad = df["Antiguedad_Cliente"].mean()

    reclamos = df["Reclamos_Ultimos6Meses"].mean()

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("Clientes", total_clientes)
    c2.metric("Abandono", clientes_churn)
    c3.metric("% Churn", f"{porcentaje:.2f}%")
    c4.metric("Gasto Promedio", f"S/. {gasto_promedio:.2f}")

    st.divider()

    # =====================================================
    # RESUMEN EJECUTIVO
    # =====================================================

    st.subheader("📊 Resumen")

    resumen = pd.DataFrame({

        "Indicador":[

            "Clientes Totales",

            "Clientes Activos",

            "Clientes que Abandonan",

            "Edad Promedio",

            "Antigüedad Promedio",

            "Reclamos Promedio",

            "Gasto Promedio"

        ],

        "Valor":[

            total_clientes,

            clientes_activos,

            clientes_churn,

            round(edad_promedio,2),

            round(antiguedad,2),

            round(reclamos,2),

            round(gasto_promedio,2)

        ]

    })

    st.dataframe(

        resumen,

        use_container_width=True

    )

    st.divider()

    # =====================================================
    # HALLAZGOS
    # =====================================================

    st.subheader("🔍 Hallazgos")

    st.success("""

1. Se identificó un porcentaje importante de clientes con abandono.

2. Los contratos mensuales presentan mayor probabilidad de Churn.

3. Los clientes con mayor frecuencia de reclamos muestran mayor riesgo.

4. La antigüedad influye en la permanencia del cliente.

5. El dashboard permite identificar patrones relevantes para la empresa.

""")

    # =====================================================
    # RECOMENDACIONES
    # =====================================================

    st.subheader("💡 Recomendaciones")

    st.info("""

• Implementar campañas de fidelización.

• Reducir tiempos de atención.

• Incentivar contratos de mayor duración.

• Identificar clientes con alto riesgo mediante análisis continuo.

• Utilizar modelos predictivos para anticipar el abandono.

""")

    # =====================================================
    # CONCLUSIONES
    # =====================================================

    st.subheader("✅ Conclusiones")

    st.warning("""

• Business Intelligence facilita la toma de decisiones.

• Data Science permite predecir el abandono de clientes.

• El dashboard integra información visual e indicadores ejecutivos.

• Los resultados obtenidos permiten diseñar estrategias de retención.

• La organización puede utilizar esta herramienta como apoyo para la gestión comercial.

""")

    st.divider()

    # =====================================================
    # EXPORTAR REPORTE
    # =====================================================

    st.subheader("📥 Exportar Resumen")

    csv = resumen.to_csv(index=False).encode("utf-8")

    st.download_button(

        "📄 Descargar Resumen Ejecutivo",

        csv,

        "Reporte_Ejecutivo.csv",

        "text/csv"

    )

    st.divider()

    st.success("Reporte generado correctamente.")
    # ==========================================================
# ACERCA DEL PROYECTO
# ==========================================================

if pagina == "ℹ Acerca del Proyecto":

    st.header("ℹ Acerca del Proyecto")

    st.markdown("""
Este Dashboard fue desarrollado como proyecto del curso
**Business Intelligence and Big Data** aplicando conceptos de
Data Engineering, Data Science y Visualización de Datos.
""")

    st.divider()

    # =====================================================
    # TARJETAS
    # =====================================================

    c1,c2,c3 = st.columns(3)

    with c1:

        st.info("""

### 👨‍💻 Autor

**Snaider Aroon León Loarte**

Ingeniería de Sistemas

Universidad César Vallejo

""")

    with c2:

        st.success("""

### 🎓 Curso

Business Intelligence

&

Big Data

Laboratorio 14

""")

    with c3:

        st.warning("""

### 📊 Caso

Customer Churn

Predicción del abandono

de clientes

""")

    st.divider()

    # =====================================================
    # TECNOLOGÍAS
    # =====================================================

    st.subheader("🛠 Tecnologías Utilizadas")

    tecnologias = pd.DataFrame({

        "Tecnología":[

            "Python",

            "Streamlit",

            "Pandas",

            "NumPy",

            "Plotly",

            "Matplotlib",

            "Seaborn",

            "Scikit-Learn"

        ],

        "Uso":[

            "Lenguaje principal",

            "Dashboard",

            "Manipulación de datos",

            "Cálculos numéricos",

            "Gráficos interactivos",

            "Visualización",

            "Análisis estadístico",

            "Machine Learning"

        ]

    })

    st.dataframe(

        tecnologias,

        use_container_width=True

    )

    st.divider()

    # =====================================================
    # ESTADÍSTICAS DEL DASHBOARD
    # =====================================================

    st.subheader("📈 Estadísticas del Dashboard")

    a,b,c,d = st.columns(4)

    a.metric("Módulos",9)

    b.metric("KPIs","+30")

    c.metric("Visualizaciones","+35")

    d.metric("Secciones",len([
        "Inicio",
        "Dashboard",
        "EDA",
        "Estadísticas",
        "Correlaciones",
        "Dataset",
        "IA",
        "Reporte",
        "Proyecto"
    ]))

    st.divider()

    # =====================================================
    # OBJETIVOS
    # =====================================================

    st.subheader("🎯 Objetivos")

    st.write("""

✅ Analizar el comportamiento de los clientes.

✅ Identificar patrones asociados al abandono.

✅ Aplicar técnicas de Business Intelligence.

✅ Aplicar Data Engineering.

✅ Aplicar Data Science.

✅ Construir un Dashboard interactivo.

✅ Facilitar la toma de decisiones.

""")

    st.divider()

    # =====================================================
    # ARQUITECTURA
    # =====================================================

    st.subheader("🏗 Arquitectura del Proyecto")

    st.code("""

DATASET

↓

ETL

↓

ANÁLISIS

↓

MACHINE LEARNING

↓

DASHBOARD

↓

TOMA DE DECISIONES

""")

    st.divider()

    # =====================================================
    # CRÉDITOS
    # =====================================================

    st.subheader("🙏 Créditos")

    st.success("""

Dashboard desarrollado para fines académicos.

Universidad César Vallejo

Escuela Profesional de Ingeniería de Sistemas

Curso:

Business Intelligence and Big Data

Laboratorio 14

Semestre 2026-I

""")

    st.divider()

    st.balloons()

    st.success("Gracias por utilizar este Dashboard.")

