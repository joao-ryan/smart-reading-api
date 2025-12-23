# 📚 Smart Reading API

> **Transforming the way you track and analyze your reading habits.**

![Status](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95%2B-green)
![Prisma](https://img.shields.io/badge/Prisma-ORM-blueviolet)

Welcome to the **Smart Reading API**! This robust backend powers intelligent reading tracking, providing analytics, session management, and book organization. Built with modern technologies for speed and reliability.

---

## 🚀 Features

-   **User Authentication**: Secure JWT-based signup and login.
-   **Book Management**: Organize your library with detailed book tracking (Status: PLAN_TO_READ, READING, COMPLETED).
-   **Smart Sessions**: log reading sessions with precise duration and page tracking.
-   **Analytics**: Get insights into your reading streak, average speed, and total consumption.
-   **Docker Ready**: Containerized for easy deployment anywhere.

---

## 🛠️ Tech Stack

-   **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - High performance, easy to learn.
-   **Database**: SQLite (Dev) / PostgreSQL (Prod ready) with [Prisma Client Python](https://prisma-client-py.readthedocs.io/).
-   **Deployment**: Docker & Vercel configuration included.

---

## ⚡ Quick Start

### Prerequisites

-   Python 3.10+
-   Pip

### 1. Clone & Install

```bash
git clone https://github.com/joao-ryan/smart-reading-api.git
cd smart-reading-api
pip install -r requirements.txt
```

### 2. Setup Database

Initialize the Prisma client and database:

```bash
prisma generate
prisma db push
```

### 3. Run Locally

```bash
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/docs` for the interactive API documentation! 📖

---

## 🐳 Docker Support

Run the entire stack with a single command:

```bash
docker-compose up --build
```

---

## 📂 Project Structure

```
smart-reading-api/
├── app/
│   ├── core/       # Config & Security
│   ├── routes/     # API Endpoints
│   ├── schemas/    # Pydantic Models
│   ├── database/   # Prisma Client
│   └── main.py     # App Entry Point
├── prisma/         # Database Schema
├── Dockerfile
└── vercel.json
```

---

## 📄 License

This project is open source. Happy Reading! 🐛📖
