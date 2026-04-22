from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('diary.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS diary (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    content TEXT,
                    date TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect('diary.db')
    c = conn.cursor()
    c.execute("SELECT * FROM diary ORDER BY id DESC")
    entries = c.fetchall()
    conn.close()
    return render_template('index.html', entries=entries)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        date = datetime.now().strftime("%d-%m-%Y %H:%M")

        conn = sqlite3.connect('diary.db')
        c = conn.cursor()
        c.execute("INSERT INTO diary (title, content, date) VALUES (?, ?, ?)",
                  (title, content, date))
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add.html')

@app.route('/view/<int:id>')
def view(id):
    conn = sqlite3.connect('diary.db')
    c = conn.cursor()
    c.execute("SELECT * FROM diary WHERE id=?", (id,))
    entry = c.fetchone()
    conn.close()
    return render_template('view.html', entry=entry)

@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('diary.db')
    c = conn.cursor()
    c.execute("DELETE FROM diary WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)