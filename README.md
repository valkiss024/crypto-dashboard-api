# 📊 Crypto Dashboard App

The app fetches live price data from CoinGecko, stores it in Redis, and displays it on a modern interactive dashboard.

## 🚀 Features
* Fetch crypto prices from using the CoinGecko API
* Store/retrieve prices using Redis for caching and speed
* Historical price chart (line chart with time range & symbol selection)
* TVL (Total Value Locked) display card for various Defi protocols 
* FastAPI backend
* Docker Compose for deployment and portability

## 📂 Project Structure
```bash
│   docker-compose.yml
│   Dockerfile
│   README.md
│   requirements.txt
│
└───app
    │   api.py
    │   cache.py
    │   main.py
    │   models.py
    │   services.py
    │   tasks.py
    │   __init__.py
    │
    └───templates
            dashboard.html
```

## 🛠️ Installation & Setup

#### 1. Clone the Repository
```bash
git clone https://github.com/valkiss024/crypto-dashboard-api.git
cd crypto-dashboard-api
```

#### 2. Create a '.env' file in the project root with the following values
```env
COINGECKO_API_KEY=your-demo-coingecko-api-key
```

#### 3. Run with Docker Compose
```bash
docker-compose up --build
```

## 🖥️ Dashboard

1. Navigate to http://localhost:8000/dashboard
2. Select a crypto symbol, time range & defi protocol
3. View:
   - Lates price for the chosen symbol
   - Price changes in the last 1, 7 & 30 days in percentage
   - TVL
   - Interactive historical price chart for the selected symbol

## 📜 API Documentation

A comprehensive & interactive API documentation by navigating to the Swagger UI at: http://localhost:8000/docs

## 🛠️ Next Steps

- SQL DB integration for persistent data storage
- Add user authentication & session management
- Add unit testing
