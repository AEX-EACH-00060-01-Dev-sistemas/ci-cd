import streamlit as st
from utils.api import OPCOES_MOEDAS, buscar_dados_api, processar_dados
from utils.charts import renderizar_grafico_barras
from utils.converter import renderizar_conversor

def main():
    st.set_page_config(page_title="Cotações AwesomeAPI", page_icon="💰", layout="centered")

    st.title("Cotação de Moedas em Relação ao Real (BRL)")
    st.markdown("Dados consumidos em tempo real utilizando o endpoint a **AwesomeAPI**.")

    moedas_selecionadas = st.multiselect(
        "Selecione as moedas para comparar:",
        options=list(OPCOES_MOEDAS.keys()),
        default=["Dólar Americano (USD)", "Euro (EUR)", "Libra Esterlina (GBP)"]
    )

    if not moedas_selecionadas:
        st.warning("Por favor, selecione ao menos uma moeda para visualizar os dados e o conversor.")
        return

    dados_brutos = buscar_dados_api(moedas_selecionadas)
    
    if dados_brutos:
        df = processar_dados(dados_brutos)
        
        if not df.empty:
            renderizar_grafico_barras(df)
            
            st.subheader("📋 Detalhes das Cotações")
            st.dataframe(
                df.style.format({
                    "Valor de Compra (R$)": "R$ {:.2f}",
                    "Variação (%)": "{:.2f}%",
                    "Máxima (R$)": "R$ {:.2f}",
                    "Mínima (R$)": "R$ {:.2f}"
                }),
                hide_index=True,
                use_container_width=True
            )
            
            renderizar_conversor(df)

if __name__ == "__main__":
    main()