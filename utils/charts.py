import streamlit as st
import plotly.express as px

def renderizar_grafico_barras(df):
    st.subheader("📊 Comparativo de Valores (Preço de Compra)")
    
    df_grafico = df.copy()
    df_grafico["Texto_Barra"] = df_grafico["Valor de Compra (R$)"].apply(lambda x: f"R$ {x:.2f}")
    
    fig = px.bar(
        df_grafico, 
        x="Moeda", 
        y="Valor de Compra (R$)", 
        text="Texto_Barra",
        color="Moeda"
    )
    
    fig.update_traces(
        textposition='outside',
        textfont=dict(size=14, color='white')
    )
    
    fig.update_layout(
        xaxis_tickangle=0,
        xaxis_title=None,
        yaxis_title="Valor (R$)",
        showlegend=False,
        margin=dict(t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)