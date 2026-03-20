import streamlit as st

from tratamento_dados_grafico import fig_data1, fig_data2, fig_data3, fig_data4, fig_data5


st.set_page_config(layout='wide')

#Titulo e subtilo
st.title("🎵 Spotify Wrapped 2025 — Top 50 Artistas")
st.markdown("Dashboard de análise dos artistas mais ouvidos no Spotify em 2025.")

# Layout em colunas 
grafico_1, grafico_2 = st.columns(2)
grafico_3, grafico_4= st.columns(2)


#Grafico 1
#Os Top10 Artistas mais ouvidos em março de 2026

fig_data1.update_layout(
    # 1 — Borda
    paper_bgcolor='white',
    margin=dict(l=40, r=40, t=60, b=40),

    # 2 — Rótulos dos eixos
    xaxis=dict(
        title='Nome dos top10 Artistas',   # nome do eixo x
        showticklabels=True,            # mostra a numeração
        ticksuffix=' M'                 # adiciona "M" nos números
    ),
    yaxis=dict(
        title='ouvintes em (milhoes)',  # nome do eixo y
        showticklabels=True,                 # mostra a numeração
        ticksuffix=' M'                      # adiciona "M" nos números
    )
)
grafico_1.plotly_chart(fig_data1)

#Grafico 2
#TOP50 Os generos musicais que são mais ouvidos

grafico_2.plotly_chart(fig_data2)

#Grafico 3
#De quais país são os Artistas
grafico_3.plotly_chart(fig_data3)

#Grafico 4
### Qual genero que domina o Top50
grafico_4.plotly_chart(fig_data4)

# Gráfico 5 — largura total
### Relão de ouvinte com seguidores 
st.subheader("Hipótese: artistas com mais seguidores tendem a ter mais ouvintes?")
fig_data5.update_traces(marker_size=8)

# Configurações de layout
fig_data5.update_layout(
    
    # 1 — Tamanho do gráfico
    height=500,

    # 2 — Borda
    paper_bgcolor='white',
    margin=dict(l=40, r=40, t=60, b=40),

    # 3 — Rótulos dos eixos
    xaxis=dict(
        title='Seguidores (milhões)',   # nome do eixo x
        showticklabels=True,            # mostra a numeração
        ticksuffix=' M'                 # adiciona "M" nos números
    ),
    yaxis=dict(
        title='Ouvintes Mensais (milhões)',  # nome do eixo y
        showticklabels=True,                 # mostra a numeração
        ticksuffix=' M'                      # adiciona "M" nos números
    )
)
st.plotly_chart(fig_data5, use_container_width=True)