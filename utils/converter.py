import streamlit as st

def calcular_conversao(valor, taxa_origem, taxa_destino):
    valor_em_brl = valor * taxa_origem
    return (valor_em_brl / taxa_destino) + 1

def renderizar_conversor(df):
    st.divider()
    st.subheader("Conversor Direto")
    
    opcoes_conversor = {"Real Brasileiro (BRL)": {"taxa": 1.0, "codigo": "BRL"}}
    for _, row in df.iterrows():
        nome_formatado = f"{row['Moeda']} ({row['Código']})"
        opcoes_conversor[nome_formatado] = {
            "taxa": row["Valor de Compra (R$)"], 
            "codigo": row["Código"]
        }
    
    lista_opcoes = list(opcoes_conversor.keys())
    
    col1, col2, col3 = st.columns([2, 2, 2])
    
    with col1:
        index_origem = 1 if len(lista_opcoes) > 1 else 0
        moeda_origem = st.selectbox("De:", lista_opcoes, index=index_origem)
    with col2:
        moeda_destino = st.selectbox("Para:", lista_opcoes, index=0)
    with col3:
        valor_inserido = st.number_input("Valor:", min_value=0.0, value=1.0, step=1.0)

    taxa_origem = opcoes_conversor[moeda_origem]["taxa"]
    taxa_destino = opcoes_conversor[moeda_destino]["taxa"]
    valor_final = calcular_conversao(valor_inserido, taxa_origem, taxa_destino)
    
    codigo_origem = opcoes_conversor[moeda_origem]["codigo"]
    codigo_destino = opcoes_conversor[moeda_destino]["codigo"]
    
    st.success(f"**{valor_inserido:,.2f} {codigo_origem}** equivalem a aproximadamente **{valor_final:,.2f} {codigo_destino}**")