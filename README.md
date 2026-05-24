# 🚀 Aprenda CI/CD na Prática: Pipeline Completo com GitHub Actions

Este repositório é um **laboratório educacional** focado em ensinar conceitos fundamentais de Infraestrutura, DevOps e Automação. 

O objetivo principal não é apenas o código da aplicação, mas sim demonstrar como construir uma **Esteira de Integração e Entrega Contínuas (CI/CD)** robusta, garantindo que o código só chegue ao ambiente de produção se for aprovado em testes de qualidade, segurança e conteinerização.

## 🎯 O que você vai aprender explorando este repositório?

* **GitHub Actions:** Como orquestrar fluxos de trabalho automatizados (`workflows`) para validar Pull Requests.
* **Continuous Integration (CI):** Validação automática de código utilizando Testes Unitários com análise de cobertura de código (Pytest + Coverage).
* **Continuous Delivery (CD):** Construção automática e validação de imagens Docker direto na esteira.
---

## 🛠️ A Arquitetura do Laboratório

Para que a nossa esteira de CI/CD tenha o que testar, desenvolvemos uma **aplicação cobaia**: um Dashboard interativo feito em Python (Streamlit) que consome dados da [AwesomeAPI](https://docs.awesomeapi.com.br/) para exibir cotações de moedas e realizar conversões.

O projeto foi dividido em pequenos módulos (`utils/`) para facilitar a criação dos testes:
1. `api.py`: Lida com requisições HTTP e estruturação do JSON.
2. `converter.py`: Lida apenas com a matemática pura e regras de negócio.
3. `charts.py`: Isola a renderização visual com Plotly.

---

## ⚙️ Entendendo o Workflow (`.github/workflows/workflow.yaml`)

O coração deste repositório está na pasta `.github/workflows/`. Toda vez que um desenvolvedor tenta enviar um código para a branch `main`, o GitHub Actions executa os seguintes passos obrigatórios:

1. **Setup do Ambiente:** Provisiona um servidor Ubuntu virtual e instala o Python 3.11.
3. **Bateria de Testes (Pytest):** Executa os testes salvos na pasta `tests/`. Garante que as funções matemáticas e as respostas da API estão retornando exatamente o esperado.
4. **Relatório de Cobertura (Coverage):** Exibe a porcentagem do projeto que está protegida pelos testes automatizados.
5. **Docker Build:** Simula a etapa de infraestrutura provando que a receita do `Dockerfile` está correta e a aplicação está pronta para ser enviada para a Nuvem (AWS, Azure, GCP).

---

## 🎓 Demonstração Prática: Como "Quebrar" a CI de Propósito

A melhor forma de entender o valor da automação é vendo ela te salvar de um erro humano. Um exemplo é alterar a lógica no código que gere um erro no build do container ou nos testes unitários, como por exemplo na branch **quebrando-o-codigo**.
