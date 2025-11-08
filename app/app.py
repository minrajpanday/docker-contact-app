from flask import Flask, request, render_template, redirect
import sqlite3, os

DB_PATH = os.environ.get("DB_PATH", "/data/contacts.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute('CREATE TABLE IF NOT EXISTS contacts (id INTEGER PRIMARY KEY, name TEXT, email TEXT, msg TEXT)')
    conn.commit()
    conn.close()

app = Flask(__name__)
init_db()

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        msg = request.form.get('message')
        conn = sqlite3.connect(DB_PATH)
        conn.execute('INSERT INTO contacts (name,email,msg) VALUES (?,?,?)', (name,email,msg))
        conn.commit()
        conn.close()
        return redirect('/')
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute('SELECT name,email,msg FROM contacts').fetchall()
    conn.close()
    return render_template('index.html', rows=rows)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
