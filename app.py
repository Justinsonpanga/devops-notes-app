from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# create database
def init_db():
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, content TEXT)')
    conn.commit()
    conn.close()

init_db()

# add note
@app.route('/add', methods=['POST'])
def add_note():
    data = request.json
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('INSERT INTO notes (content) VALUES (?)', (data['content'],))
    conn.commit()
    conn.close()
    return {"message": "Note added"}

# view notes
@app.route('/notes', methods=['GET'])
def get_notes():
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('SELECT * FROM notes')
    notes = c.fetchall()
    conn.close()
    return jsonify(notes)

@app.route('/')
def home():
    return "Notes API is running 🚀"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)