import sqlite3
from flask import Flask, render_template, request, jsonify
from datetime import datetime
import time
import os

app = Flask(
    __name__,
    template_folder=os.path.join(os.getcwd(), 'templates'),
    static_folder=os.path.join(os.getcwd(), 'static')
)

def get_db():
    return sqlite3.connect('database.db')

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id INTEGER,
            sender TEXT,
            content TEXT,
            time TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# 🧠 IA LOCAL (MEJORADA)
def generate_response(message):
    msg = message.lower()

    if "hola" in msg:
        return "¡Hola! 👋 ¿En qué puedo ayudarte hoy?"

    if "logica" in msg:
        return "La lógica de programación consiste en resolver problemas mediante pasos estructurados y ordenados."

    if "python" in msg:
        return "Python es un lenguaje versátil 🐍 usado en desarrollo web, IA y automatización."

    return "Interesante 🤔, cuéntame más sobre eso."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/test')
def test():
    return "OK FUNCIONANDO"

@app.route('/new_chat', methods=['POST'])
def new_chat():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO chats (title) VALUES ('Nuevo Chat')")
    chat_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return jsonify({"chat_id": chat_id})

@app.route('/chats')
def chats():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title FROM chats ORDER BY id DESC")
    data = cursor.fetchall()

    conn.close()
    return jsonify(data)

@app.route('/messages/<int:chat_id>')
def messages(chat_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT sender, content FROM messages WHERE chat_id=?", (chat_id,))
    data = cursor.fetchall()

    conn.close()
    return jsonify(data)

@app.route('/send', methods=['POST'])
def send():
    data = request.json
    chat_id = data['chat_id']
    message = data['message']

    conn = get_db()
    cursor = conn.cursor()

    # Usuario
    cursor.execute(
        "INSERT INTO messages (chat_id, sender, content, time) VALUES (?, ?, ?, ?)",
        (chat_id, "user", message, datetime.now().strftime("%H:%M"))
    )

    # IA
    response = generate_response(message)

    cursor.execute(
        "INSERT INTO messages (chat_id, sender, content, time) VALUES (?, ?, ?, ?)",
        (chat_id, "bot", response, datetime.now().strftime("%H:%M"))
    )

    conn.commit()
    conn.close()

    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)