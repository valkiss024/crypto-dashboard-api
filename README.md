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
<br><br>
<img width="1256" height="226" alt="image" src="https://github.com/user-attachments/assets/0a508f3e-4ef5-42c7-8cca-1e05c2fd3396" />
<br><br>
4. View:
   - Lates price for the chosen symbol
   - Price changes in the last 1, 7 & 30 days in percentage
   - TVL
   <br><br>
   <img width="1000" height="260" alt="image" src="https://github.com/user-attachments/assets/5123dedb-c79d-4dad-b889-a7f8f6bbcadf" />
    <br><br>
   - Interactive historical price chart for the selected symbol
   <br><br>
   <img width="986" height="664" alt="image" src="https://github.com/user-attachments/assets/6a403605-0e7e-4cff-a50d-987aaa48dd4a" />


## 📜 API Documentation

A comprehensive & interactive API documentation by navigating to the Swagger UI at: http://localhost:8000/docs
<br><br>
<img width="1456" height="628" alt="image" src="https://github.com/user-attachments/assets/8c09da0a-91f2-46c0-9dd0-ff896ed4aef0" />


## 🛠️ Next Steps

- SQL DB integration for persistent data storage
- Add user authentication & session management
- Add unit testing

