# 🛒 ShopAI - AI-Powered Shopping Website

**Student:** Nour Karawani  
**Course:** AI Developer — Final Project  
**Tech Stack:** FastAPI · MySQL · Redis · Docker · Streamlit · OpenAI GPT · scikit-learn

---

## 📖 Project Overview

ShopAI is a full end-to-end AI-powered shopping website with a FastAPI backend, MySQL database, Redis caching, Streamlit frontend, and a ChatGPT-powered shopping assistant.

---

## 🚀 Quick Start

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop)

### Setup & Run
```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/shopping-website.git
cd shopping-website

# 2. Add your OpenAI API key to .env
# Open .env and replace the placeholder with your real key

# 3. Start everything
docker-compose up --build
```

### Access
| Service | URL |
|---|---|
| 🌐 Frontend (Streamlit) | http://localhost:8501 |
| ⚙️ Backend API Docs | http://localhost:8000/docs |

---

## 🏗️ Architecture

```
Routes → Controllers → Services → Repositories → Database
```

```
shopping/
├── backend/
│   └── app/
│       ├── models/        # SQLAlchemy DB models
│       ├── schemas/       # Pydantic validation schemas
│       ├── repositories/  # DB access only
│       ├── services/      # Business logic
│       ├── controllers/   # Wire services together
│       └── routes/        # HTTP endpoints
├── frontend/              # Streamlit UI (4 pages)
├── ml/                    # ML model + dataset
└── docker-compose.yml
```

---

## ✨ Features

| Feature | Details |
|---|---|
| 🔐 Auth | JWT tokens, bcrypt password encryption |
| 📦 Products | 12 seeded items, search by name/price/stock |
| 🛒 Orders | TEMP/CLOSE order system, auto stock update |
| ❤️ Favorites | Persistent per-user favorites list |
| 🤖 Chat | GPT-powered assistant, 5 prompts/session limit |
| 💾 Caching | Redis caches item listings for performance |
| 🧠 ML Bonus | Random Forest churn prediction model |

---

## 🧠 ML Bonus — Churn Prediction

Predicts whether a user is likely to stop using the site based on their order history.

```bash
cd ml
pip install scikit-learn pandas joblib
python train_model.py
```

---

## 🛑 Stop
```bash
docker-compose down
```
