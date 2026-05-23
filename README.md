# Linux Command Executor API

A simple FastAPI project that executes predefined Linux system commands and returns the output in JSON format.

This project is built as part of a DevOps learning task to understand FastAPI, Linux commands, and subprocess handling in Python.

---

## 🚀 Project Overview

This API allows users to fetch basic system information like uptime, disk usage, memory usage, and current user using Linux commands.

All commands are predefined for security purposes. No custom command execution is allowed.

---

## 🛠 Tech Stack

- Python
- FastAPI
- Uvicorn
- Linux Commands
- Subprocess Module
- Git & GitHub

---

## 📁 Project Structure

linux-command-executor-api/
│
├── main.py
├── routes/
│ ├── init.py
│ └── system_routes.py
│
├── utils/
│ ├── init.py
│ └── command_executor.py
│
├── requirements.txt
└── README.md


---

## ⚙️ Installation & Setup

### 1. Clone Repository
```bash
git clone https://github.com/your-username/linux-command-executor-api.git
cd linux-command-executor-api
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn
pip freeze > requirements.txt
```

---

## 🚀 Running the API

Use uvicorn to run the FastAPI application:

```bash
uvicorn main:app --reload
```

- **Main Application**: `main.py`
- **Host**: `localhost`
- **Port**: `8000`

---

## 🎯 API Endpoints

### Root
- **GET /**
  - Returns a welcome message.

### Health Check
- **GET /health**
  - Returns API status.

### System Commands
- **GET /system/uptime**
  - Returns system uptime using `uptime` command.

- **GET /system/disk**
  - Returns disk usage using `df -h` command.

- **GET /system/memory**
  - Returns memory information using `free -m` command.

- **GET /system/user**
  - Returns current logged-in user using `whoami` command.

---

## 📝 Requirements

```
FastAPI==0.110.0
uvicorn==0.27.0
pydantic==2.7.0
python-multipart==0.0.7
```

## 🎓 Learning Points

This project helped me learn:
- FastAPI basics (routers, requests, responses)
- Subprocess module for command execution
- Project structure and modular architecture
- Error handling in FastAPI
- Working with JSON responses
- Basic Linux commands

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
