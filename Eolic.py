%%writefile Eolic.py
import numpy as np
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.write(''' # Predicción de eficiencia energética ''')
st.image("Eolica.jpg", caption="Aerogenerador para estimar la eficiencia energética a partir de condiciones atmosféricas.")

st.header('Datos de evaluación')

def user_input_features():
    Velocidad_Viento_ms = st.number_input('Velocidad del viento (m/s):', min_value=0.0, max_value=50.0, value=12.0, step=0.1)
    Temperatura_Ambiente_C = st.number_input('Temperatura ambiente (°C):', min_value=-30.0, max_value=60.0, value=20.0, step=0.1)
    Presion_Atmosferica_hPa = st.number_input('Presión atmosférica (hPa):', min_value=800.0, max_value=1100.0, value=1013.25, step=0.1)

    user_input_data = {
        'Velocidad_Viento_ms': Velocidad_Viento_ms,
        'Temperatura_Ambiente_C': Temperatura_Ambiente_C,
        'Presion_Atmosferica_hPa': Presion_Atmosferica_hPa
    }

    features = pd.DataFrame(user_input_data, index=[0])
    return features

df_input = user_input_features()

eolica = pd.read_csv('Eolica2.csv')
X = eolica[['Velocidad_Viento_ms', 'Temperatura_Ambiente_C', 'Presion_Atmosferica_hPa']]
Y = eolica['Eficiencia_Energetica_kWh']

modelo = LinearRegression()
modelo.fit(X, Y)

prediction = modelo.predict(df_input)

st.subheader('Eficiencia energética esperada')
st.write(f'{prediction[0]:.2f} kWh')
