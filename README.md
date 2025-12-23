<div align="center">

# 📚 Smart Reading API

> **Transforme a maneira como você rastreia e analisa seus hábitos de leitura.**

![Status](https://img.shields.io/badge/Status-Ativo-success)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95%2B-green)
![Prisma](https://img.shields.io/badge/Prisma-ORM-blueviolet)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)

[Funcionalidades](#-funcionalidades) • [Tecnologias](#-tecnologias) • [Instalação](#-instalação) • [Como Usar](#-como-usar) • [Estrutura](#-estrutura-do-projeto)

</div>

---

## 🚀 Sobre o Projeto

A **Smart Reading API** é uma solução backend robusta para gerenciamento inteligente de leituras. Projetada com arquitetura moderna, ela oferece rastreamento detalhado de sessões, análise de métricas de leitura e organização de biblioteca pessoal.

Seja você um leitor ávido querendo otimizar seu tempo ou um desenvolvedor buscando uma referência de API bem estruturada, este projeto é para você.

---

## ✨ Funcionalidades

-   🔒 **Autenticação Segura**: Login e Registro de usuários com JWT (JSON Web Tokens) e hash de senhas via Bcrypt.
-   📚 **Gestão de Acervo**: Crie, liste e organize seus livros com status personalizados (Planejando Ler, Lendo, Concluído).
-   ⏱️ **Sessões Inteligentes**: Cronometre suas leituras e registre o progresso de páginas com precisão.
-   📊 **Análise de Métricas**: Insights automáticos sobre sequência de dias lendo (streak), velocidade média e volume total lido.
-   🐳 **Docker Ready**: Containerização completa para deploy fácil em qualquer ambiente.

---

## 🛠️ Tecnologias

Este projeto foi construído utilizando as melhores práticas e ferramentas do mercado:

-   **Linguagem**: [Python 3.10+](https://www.python.org/)
-   **Framework Web**: [FastAPI](https://fastapi.tiangolo.com/) - Alta performance e fácil documentação.
-   **ORM**: [Prisma Client Python](https://prisma-client-py.readthedocs.io/) - Type-safe e intuitivo.
-   **Banco de Dados**: SQLite (Dev) / PostgreSQL (Prod).
-   **DevOps**: Docker & Docker Compose.

---

## ⚡ Instalação

### Pré-requisitos

-   Python 3.10+
-   Pip
-   Git

### 1. Clone o Repositório

```bash
git clone https://github.com/joao-ryan/smart-reading-api.git
cd smart-reading-api
```

### 2. Instale as Dependências

```bash
pip install -r requirements.txt
```

### 3. Configure o Banco de Dados

Inicialize o cliente Prisma e o banco de dados SQLite:

```bash
prisma generate
prisma db push
```

---

## 📖 Como Usar

### Rodando Localmente

Inicie o servidor de desenvolvimento:

```bash
uvicorn app.main:app --reload
```

Acesse a documentação interativa em: `http://localhost:8000/docs`

### Rodando com Docker 🐳

Suba todo o ambiente com um único comando:

```bash
docker-compose up --build
```

---

## 📂 Estrutura do Projeto

```
smart-reading-api/
├── app/
│   ├── core/       # Configurações & Segurança
│   ├── routes/     # Rotas da API (Endpoints)
│   ├── schemas/    # Modelos Pydantic (Validação)
│   ├── database/   # Cliente Prisma
│   └── main.py     # Ponto de Entrada da Aplicação
├── prisma/         # Schema do Banco de Dados
├── Dockerfile      # Configuração da Imagem Docker
└── vercel.json     # Configuração de Deploy Serverless
```

---

## 📄 Licença

Este projeto é open source. Feito com 💙 por [João Ryan](https://github.com/joao-ryan). Boa Leitura! 🐛📖
