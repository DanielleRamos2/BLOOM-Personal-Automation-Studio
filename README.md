# 🌸 BLOOM | Personal Automation Studio

**Sua rotina organizada, suas ferramentas em um só lugar e suas tarefas mais simples.**

O **BLOOM** é uma aplicação desktop desenvolvida em Python, criada com o objetivo de centralizar ferramentas, facilitar o acesso aos ambientes de trabalho e estudo e tornar as atividades do dia a dia mais práticas por meio da automação.

A ideia surgiu de uma necessidade pessoal: queria ligar meu notebook, abrir o Bloom e encontrar tudo o que preciso para começar o dia, sem precisar procurar cada ferramenta ou abrir diversas abas manualmente.

Assim, decidi transformar essa ideia em um projeto próprio!

---

## ✨ Funcionalidades

O Bloom reúne diferentes ambientes e recursos em uma única aplicação:

- **Faculdade:** acesso rápido às plataformas e ferramentas utilizadas na rotina acadêmica.
- **Estudo pessoal:** centralização dos recursos utilizados para estudos e aprendizado.
- **Começar o dia:** acesso às ferramentas utilizadas na organização da rotina diária.
- **Desenvolvimento:** ambiente dedicado às ferramentas de programação e desenvolvimento de projetos.
- **Central de automações:** integração com o n8n para executar automações a partir do aplicativo.
- **Integração com Google Calendar:** criação de eventos diretamente pelo Bloom, utilizando workflows no n8n.
- **Minha agenda:** atalho para acessar o Google Calendar e visualizar os compromissos.
- **Configurações:** personalização dos links e ferramentas utilizados em cada ambiente.

## ⚙️ Tecnologias utilizadas

| Tecnologia | Aplicação no projeto |
|---|---|
| Python | Linguagem principal e lógica da aplicação |
| CustomTkinter | Desenvolvimento da interface gráfica |
| Pillow (PIL) | Manipulação e utilização de imagens |
| n8n | Criação e execução de workflows de automação |
| Docker | Execução do ambiente local do n8n |
| Google Calendar | Integração para criação e gerenciamento de eventos |

## 🔗 Como funciona a integração

Um dos recursos do Bloom é a comunicação com o n8n para automatizar a criação de eventos no Google Calendar.

O fluxo funciona da seguinte maneira:

1. O usuário solicita a criação de um evento pelo Bloom.
2. A aplicação Python envia os dados para um Webhook do n8n.
3. O n8n recebe as informações e executa o workflow configurado.
4. O Google Calendar recebe a solicitação e cria o evento.
5. O resultado retorna para a aplicação.

**Fluxo de integração:**

`Bloom (Python) → Webhook (n8n) → Google Calendar → Resposta ao Bloom`

## 🎯 Objetivos do projeto

O desenvolvimento do Bloom tem como principais objetivos:

- Aplicar conhecimentos de Python no desenvolvimento de uma aplicação desktop.
- Explorar a automação de processos e a integração entre diferentes sistemas.
- Desenvolver soluções para necessidades reais do cotidiano.
- Aprender, na prática, sobre comunicação entre aplicações, APIs e workflows.
- Construir um ambiente pessoal que contribua para a produtividade e organização.

## 🚀 Próximos passos

O Bloom é um projeto em evolução. Novas funcionalidades e melhorias poderão ser incorporadas conforme surgirem novas necessidades e oportunidades de aprendizado.

## 👩‍💻 Desenvolvimento

Projeto idealizado e desenvolvido individualmente como parte da minha jornada de aprendizado em Ciência da Computação, com foco em Python, automação de processos e integração de sistemas.
