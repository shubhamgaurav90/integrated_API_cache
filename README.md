# 🚀 R11 - Integrated API Caching Service

## 📌 Project Overview

The **Integrated API Caching Service** is a FastAPI-based web application that caches responses from an external API using **Redis** with a **60-second Time-To-Live (TTL)**. By storing API responses in Redis, the application reduces unnecessary external API calls and improves response time.

This project was developed as part of the **R11 Internship Assignment**.

---

# 🎯 Problem Statement

Build a FastAPI service that:

* Fetches data from an external API.
* Stores the API response in Redis.
* Caches the response for **60 seconds (TTL)**.
* Returns cached data whenever available.
* Measures the response time.
* Indicates whether the response was served from the cache.

---

# ✨ Features

* FastAPI REST API
* Redis-based caching
* 60-second Time-To-Live (TTL)
* Automatic cache expiration
* External API integration
* Response time measurement
* JSON response format
* Environment variable configuration
* Interactive Swagger API documentation
* Unit testing with Pytest

---

# 🛠️ Technologies Used

* Python 3.11+
* FastAPI
* Redis (Memurai)
* Uvicorn
* Requests
* python-dotenv
* Pytest

---

# 📂 Project Structure

```text id="k8htyq"
R11-Integrated-API-Caching-Service/
│
├── shubh/
├── tests/
│   └── test_api.py
│
├── app.py
├── cache.py
├── config.py
├── test_cache.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

# ⚙️ Installation Guide

## 1. Clone the Repository

```bash id="3ixjg8"
git clone https://github.com/your-username/R11-Integrated-API-Caching-Service.git
cd R11-Integrated-API-Caching-Service
```

Replace `your-username` with your GitHub username.

---

## 2. Create a Virtual Environment

```bash id="cgbc95"
python -m venv shubh
```

---

## 3. Activate the Virtual Environment

### Windows

```bash id="rypnm7"
shubh\Scripts\activate
```

### Linux/macOS

```bash id="9pvrzd"
source shubh/bin/activate
```

---

## 4. Install Dependencies

```bash id="b7zrgw"
pip install -r requirements.txt
```

---

## 5. Configure Environment Variables

Create a `.env` file in the project root.

```env id="1xhmcn"
REDIS_HOST=localhost
REDIS_PORT=6379
TTL=60
```

---

## 6. Start Redis (Memurai)

Ensure the Redis service is running.

To verify:

```bash id="2ys9aq"
redis-cli ping
```

Expected output:

```text id="pn4dpc"
PONG
```

---

## 7. Run the Application

```bash id="yc0o0j"
uvicorn app:app --reload
```

The application will start at:

```text id="gh8awh"
http://127.0.0.1:8000
```

Swagger API Documentation:

```text id="jlwmh7"
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoints

| Method | Endpoint  | Description                      |
| ------ | --------- | -------------------------------- |
| GET    | `/`       | Returns a welcome message        |
| GET    | `/health` | Checks application health        |
| GET    | `/todo`   | Returns cached or fresh API data |

---

# 🔄 Application Workflow

1. The client sends a request to `/todo`.
2. The application checks Redis for cached data.
3. If cached data is available:

   * Return the cached response.
   * Set `"cache_hit": true`.
4. If cached data is not available:

   * Fetch data from the external API.
   * Store the response in Redis for **60 seconds**.
   * Return the API response.
   * Set `"cache_hit": false`.

---

# 🧪 Sample API Response

## First Request

```json id="h6nksf"
{
  "cache_hit": false,
  "data": {
    "userId": 1,
    "id": 1,
    "title": "delectus aut autem",
    "completed": false
  },
  "response_time": "0.214s"
}
```

---

## Second Request (Within 60 Seconds)

```json id="el76zr"
{
  "cache_hit": true,
  "data": {
    "userId": 1,
    "id": 1,
    "title": "delectus aut autem",
    "completed": false
  },
  "response_time": "0.001s"
}
```

---

# ⚠️ Edge Cases Handled

* Cache miss
* Cache expiration after 60 seconds
* External API request failures
* Redis cache retrieval
* Environment-based configuration

---

# 🧪 Running Tests

Run the following command:

```bash id="0z40dd"
pytest
```

---

# 📦 Dependencies

```text id="xkjh4z"
fastapi
uvicorn
redis
requests
python-dotenv
pytest
httpx
```

---

# 🎯 Expected Outcome

* Faster API responses through Redis caching.
* Reduced external API calls.
* Automatic cache invalidation after 60 seconds.
* Clean, modular, and scalable FastAPI application.

---

# 👨‍💻 Author

**Shubham Sharma**

B.Tech Computer Science & Engineering

R11 - Integrated API Caching Service

2026

---

# 📄 License

This project was developed for educational and internship purposes.
