import streamlit as st
import pandas as pd
import plotly.express as px


#Carregar Dados
@st.cache_data
def carregar_dados():
    return pd.read_csv('spotify_artists.csv')
dataset = carregar_dados()



#Grafico 1
#Os Top10 Artistas mais ouvidos em março de 2026
top10_artistas = dataset.nlargest(10,'monthly_listeners_millions_mar2026')[['artist_name','monthly_listeners_millions_mar2026']]
top10_artistas = top10_artistas.sort_values('monthly_listeners_millions_mar2026')
fig_data1 = px.bar(top10_artistas, x = 'artist_name', y='monthly_listeners_millions_mar2026', title='Os Top10 Artistas mais populares de 2025')


#Grafico 2
#TOP50 Os generos musicais que são mais ouvidos
df_contagem = dataset.groupby('primary_genre').count().reset_index()
fig_data2 = px.pie(df_contagem, values='artist_name', names='primary_genre', title='TOP50 Os generos musicais mais ouvidos')

#Grafico 3
#De quais país são os Artistas
contagem_pais = dataset.groupby('country').count().reset_index()
fig_data3 = px.pie(contagem_pais, values='artist_name', names='country', title='De quais país são os Artistas')

#Grafico 4
### Qual genero que domina o Top50
contagem_gen = dataset.groupby('gender').count().reset_index()
fig_data4 = px.pie(contagem_gen, values='artist_name', names='gender', color='gender',title='Qual genero que domina o Top50')

#Grafico 5
### Relão de ouvinte com seguidores 
df_ouvinte_seguidor = dataset[['monthly_listeners_millions_mar2026','followers_millions']]
eixo_y='monthly_listeners_millions_mar2026'
eixo_x= 'followers_millions'
fig_data5 = px.scatter(df_ouvinte_seguidor, eixo_x, eixo_y ) 
fig_data5.update_traces ( marker_size = 8 )