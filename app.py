
import streamlit as st
import pandas as pd
import plotly.express as px

st.title('Análise de anúncios de veículos')

st.write(
    'Este aplicativo permite explorar dados de anúncios de veículos e visualizar informações sobre preços e quilometragem.'
)

car_data = pd.read_csv('vehicles_us.csv')

st.header('Análise dos preços')

if st.button('Gerar histograma de preços'):
    fig = px.histogram(
        car_data,
        x='price',
        title='Distribuição dos preços dos veículos',
        labels={'price': 'Preço (US$)'},
        nbins=50
    )
    st.plotly_chart(fig, use_container_width=True)

st.header('Análise da quilometragem')

if st.button('Gerar gráfico de quilometragem'):
    fig = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Relação entre quilometragem e preço',
        labels={
            'odometer': 'Quilometragem (milhas)',
            'price': 'Preço (US$)'
        }
    )
    st.plotly_chart(fig, use_container_width=True)
