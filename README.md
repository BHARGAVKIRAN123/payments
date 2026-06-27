# 💳 Real-Time Payment Tracking System

📌 **Overview**  
This project demonstrates a **Flask API** that captures external payment events via webhooks and stores them in **MySQL** for instant reporting.  
It simulates how modern businesses track transactions in real time — a skill highly relevant for data engineering and instant reporting.

---

## ⚙️ Setup Instructions
1. Clone the repo:
   ```bash
   git clone https://github.com/BHARGAVKIRAN123/payments.git
2. Install dependencies:
  pip install -r requirements.txt
3. Run the app:
  python app.py
4. Test with a sample webhook call (PowerShell):
  Invoke-RestMethod -Uri http://127.0.0.1:5000/webhook -Method POST -Body (@{payment_id=1; amount=100; status="success"} | ConvertTo-Json) -ContentType "application/json"


