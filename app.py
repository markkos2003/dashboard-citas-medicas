import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página web
st.set_page_config(page_title="Dashboard Hospital", layout="wide")

# Título Principal
st.title('🏥 Plataforma Inteligente de Gestión de Citas Médicas')
st.markdown('### Hospital de Lima Norte - Panel de Control de Analítica')
st.write('Este dashboard analiza el comportamiento de las citas médicas, cancelaciones y predicciones de demanda.')

# Cargar los datos generados
@st.cache_data
def load_data():
    df = pd.read_csv('citas_medicas.csv')
    df['fecha'] = pd.to_datetime(df['fecha'])
    df['mes'] = df['fecha'].dt.month
    return df

df = load_data()

# Crear métricas clave en la parte superior (KPIs)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Citas Analizadas", f"{len(df):,}")
with col2:
    tasa_cancelacion = (df['estado'] == 'Cancelada').mean() * 100
    st.metric("Tasa de Cancelación", f"{tasa_cancelacion:.2f}%")
with col3:
    edad_promedio = df['edad'].mean()
    st.metric("Edad Promedio Pacientes", f"{int(edad_promedio)} años")

st.markdown("---")

# Layout de gráficos en dos columnas
col_izq, col_der = st.columns(2)

with col_izq:
    st.subheader('📊 Citas por Especialidad (Demanda)')
    conteo_especialidades = df['especialidad'].value_counts().reset_index()
    conteo_especialidades.columns = ['Especialidad', 'Cantidad']
    
    fig1 = px.bar(
        conteo_especialidades,
        x='Especialidad',
        y='Cantidad',
        color='Especialidad',
        text_auto=True
    )
    st.plotly_chart(fig1, use_container_width=True)

with col_der:
    st.subheader('🍕 Estado General de las Citas')
    fig2 = px.pie(
        df,
        names='estado',
        color='estado',
        color_discrete_map={'Atendida':'#2ca02c', 'Cancelada':'#d62728', 'No asistió':'#ff7f0e'}
    )
    st.plotly_chart(fig2, use_container_width=True)

# Gráfico de línea inferior (Tendencia por mes)
st.subheader('📈 Tendencia Histórica de Citas por Mes')
citas_mes = df.groupby('mes').size().reset_index(name='Cantidad de Citas')

fig3 = px.line(
    citas_mes,
    x='mes',
    y='Cantidad de Citas',
    markers=True,
    labels={'mes': 'Número de Mes'}
)
st.plotly_chart(fig3, use_container_width=True)
