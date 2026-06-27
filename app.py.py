from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="realtime_demo"
)
cursor = db.cursor()

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    user_id = data['user_id']
    amount = data['amount']
    status = data['status']

    # Insert into MySQL
    cursor.execute(
        "INSERT INTO payments (user_id, amount, status) VALUES (%s, %s, %s)",
        (user_id, amount, status)
    )
    db.commit()

    return jsonify({"message": "Payment recorded successfully"}), 200

if __name__ == '__main__':
    app.run(port=5000)
