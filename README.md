# Introdução ao CI/CD: Automatizando o Trabalho Chato

## Atenção
Este vídeo também ajuda a entender melhor os conceitos deste repositório e serve de apoio para por em prática os conceitos aqui apresentados: https://youtu.be/Ycz8WD-moaU 
Bem-vindo(a) ao repositório de CI/CD do nosso projeto de extensão! 

CI/CD, ou Continuous Integration/Continuous Delivery, é um conceito que foi criado para melhorar o processo de desenvolvimento e entrega de projetos de software. 

Se você já passou horas tentando descobrir por que um código funcionava na sua máquina, mas quebrava completamente quando juntava com a parte do seu colega, saiba que o CI/CD foi inventado justamente para evitar esse tipo de dor de cabeça. A ideia é tirar o peso do trabalho repetitivo (e sujeito a erros humanos) das suas costas e deixar que os uma automação faça as checagens pesadas por você.

Neste repositório, vamos entender na prática o que é CI/CD e colocar a mão na massa com um projeto prático.

---

## O que é CI/CD?

CI/CD é como criar um pipeline inteligente para o código. Em vez de você testar tudo na mão, compilar o projeto e subir os arquivos para o servidor manualmente, configuramos ferramentas para criar uma uma "esteira" de processos. 

Esse pipeline é ativado automaticamente toda vez que alguém faz uma alteração no código do repositório. Conforme o código passa por essa esteira, o pipeline aplica testes, validações estruturais e, por fim, sobe o projeto em uma nova versão pronta para uso.

### CI: Integração Contínua (Continuous Integration)

A Integração Contínua é a primeira fase do nosso pipeline. O objetivo dela é avaliar se as alterações recentes feitas no código se integram perfeitamente ao ecossistema da aplicação, garantindo que o novo código não quebre o que já estava funcionando.
Sempre que um desenvolvedor envia código novo para o GitHub (através de um push ou pull request), o CI entra em ação e pode executar tarefas como:
* Análise Estática (Linting): Verifica se o código foi escrito seguindo as boas práticas e os padrões do projeto.
* Build (Construção): Tenta "montar" a aplicação para garantir que não existem erros de compilação ou de sintaxe.
* Testes Automatizados: Roda a bateria de testes que os desenvolvedores escreveram. Se uma única funcionalidade falhar, o CI acende um alerta vermelho e pode reprovar o código, impedindo que o erro vá para frente.

Em suma, o CI é o controle de qualidade rigoroso que garante que o seu código está correto.

### CD: Entrega ou Implantação Contínua (Continuous Delivery/Deployment)

É o processo de pegar esse código validado e levá-lo até o ambiente final. O pipeline prepara, constrói e empacota toda a aplicação, deixando-a pronta para ir ao ar. Em alguns casos, pode ser configurada inclusive a subida em produção de forma automática sem intervenção humana.

Portanto, o CD é o serviço de entrega rápido e seguro que leva o código até o usuário final.

---

## Ferramentas mais comuns

Hoje em dia, o mercado de tecnologia utiliza diversas ferramentas para criar essas esteiras automatizadas. Neste repositório, focaremos na mais acessível delas, mas é bom conhecer os nomes das principais:

* GitHub Actions: Integrado direto no GitHub, é o que vamos usar aqui!
* GitLab CI/CD: Muito popular em empresas que usam a plataforma do GitLab.
* Jenkins: Uma ferramenta clássica e muito poderosa para pipelines complexos.

Prepare seu ambiente, acesse as instruções na pasta do projeto e vamos construir nosso primeiro pipeline!

## Exemplo de CI/CD na Prática: Pipeline Completo com GitHub Actions

Este repositório é um laboratório educacional focado em ensinar conceitos fundamentais de Infraestrutura, DevOps e Automação. 

O objetivo principal não é apenas o código da aplicação, mas sim demonstrar como construir uma **Esteira de Integração e Entrega Contínuas (CI/CD)** robusta, garantindo que o código só chegue ao ambiente de produção se for aprovado em testes de qualidade, segurança e conteinerização.

### O que você vai aprender explorando este repositório?

* **GitHub Actions:** Como orquestrar fluxos de trabalho automatizados (`workflows`) para validar Pull Requests.
* **Continuous Integration (CI):** Validação automática de código utilizando Testes Unitários com análise de cobertura de código (Pytest + Coverage).
* **Continuous Delivery (CD):** Construção automática e validação de imagens Docker direto na esteira.
---

### A Arquitetura do Laboratório

Para que a nossa esteira de CI/CD tenha o que testar, desenvolvemos uma **aplicação cobaia**: um Dashboard interativo feito em Python (Streamlit) que consome dados da [AwesomeAPI](https://docs.awesomeapi.com.br/) para exibir cotações de moedas e realizar conversões.

O projeto foi dividido em pequenos módulos (`utils/`) para facilitar a criação dos testes:
1. `api.py`: Lida com requisições HTTP e estruturação do JSON.
2. `converter.py`: Lida apenas com a matemática pura e regras de negócio.
3. `charts.py`: Isola a renderização visual com Plotly.

---

### Entendendo o Workflow (`.github/workflows/workflow.yaml`)

O coração deste repositório está na pasta `.github/workflows/`. Toda vez que um desenvolvedor tenta enviar um código para a branch `main`, o GitHub Actions executa os seguintes passos obrigatórios:

1. **Setup do Ambiente:** Provisiona um servidor Ubuntu virtual e instala o Python 3.11.
3. **Bateria de Testes (Pytest):** Executa os testes salvos na pasta `tests/`. Garante que as funções matemáticas e as respostas da API estão retornando exatamente o esperado.
4. **Relatório de Cobertura (Coverage):** Exibe a porcentagem do projeto que está protegida pelos testes automatizados.
5. **Docker Build:** Simula a etapa de infraestrutura provando que a receita do `Dockerfile` está correta e a aplicação está pronta para ser enviada para a Nuvem (AWS, Azure, GCP).

---

### Demonstração Prática: Como "Quebrar" a CI de Propósito

A melhor forma de entender o valor da automação é vendo ela te salvar de um erro humano. Um exemplo é alterar a lógica no código que gere um erro no build do container ou nos testes unitários, como por exemplo na branch **quebrando-o-codigo**.
