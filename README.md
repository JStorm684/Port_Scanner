# 🔐 Multi-Threaded Port Scanner with Service Detection

A Python-based multi-threaded TCP port scanner that identifies open ports and detects running services using banner grabbing.  
This project is designed for learning networking, reconnaissance, and basic cybersecurity concepts.

---

## 📌 Features

- Multi-threaded scanning for faster execution
- Scans ports **1–1024**
- Detects open TCP ports
- Identifies services using banner grabbing
- Simple and beginner-friendly implementation
- Ethical and educational use only

---

## 🛠️ Technologies Used

- Python 3
- Socket Programming
- Threading (Concurrency)
- Git & GitHub

---

## 🚀 How It Works

1. User provides a target IP address or domain name
2. The scanner creates multiple threads
3. Each thread scans a port using TCP connection
4. If the port is open, the service banner is captured
5. Results are displayed in real time

---

## ▶️ Usage

### Clone the repository
```bash
git clone https://github.com/<your-username>/port-scanner.git
cd port-scanner
