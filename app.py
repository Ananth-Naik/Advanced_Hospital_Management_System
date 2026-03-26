
from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "hospital123"

def get_db():
    conn = sqlite3.connect('hospital.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    
    if username == "admin" and password == "admin":
        session['user'] = username
        return redirect('/dashboard')
    return "Invalid Login"

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    return render_template('dashboard.html')

@app.route('/patients')
def patients():
    conn = get_db()
    data = conn.execute("SELECT * FROM patients").fetchall()
    conn.close()
    return render_template('patients.html', patients=data)

@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    disease = request.form['disease']
    
    conn = get_db()
    conn.execute("INSERT INTO patients (name,age,disease) VALUES (?,?,?)",(name,age,disease))
    conn.commit()
    conn.close()
    return redirect('/patients')

@app.route('/doctors')
def doctors():
    conn = get_db()
    data = conn.execute("SELECT * FROM doctors").fetchall()
    conn.close()
    return render_template('doctors.html', doctors=data)

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    name = request.form['name']
    specialization = request.form['specialization']
    
    conn = get_db()
    conn.execute("INSERT INTO doctors (name,specialization) VALUES (?,?)",(name,specialization))
    conn.commit()
    conn.close()
    return redirect('/doctors')

@app.route('/appointments')
def appointments():
    conn = get_db()
    data = conn.execute("SELECT * FROM appointments").fetchall()
    conn.close()
    return render_template('appointments.html', appointments=data)

@app.route('/add_appointment', methods=['POST'])
def add_appointment():
    patient = request.form['patient']
    doctor = request.form['doctor']
    date = request.form['date']
    
    conn = get_db()
    conn.execute("INSERT INTO appointments (patient,doctor,date) VALUES (?,?,?)",(patient,doctor,date))
    conn.commit()
    conn.close()
    return redirect('/appointments')

if __name__ == "__main__":
    conn = get_db()
    conn.execute("CREATE TABLE IF NOT EXISTS patients (id INTEGER PRIMARY KEY,name TEXT,age TEXT,disease TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS doctors (id INTEGER PRIMARY KEY,name TEXT,specialization TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS appointments (id INTEGER PRIMARY KEY,patient TEXT,doctor TEXT,date TEXT)")
    conn.close()
    app.run(debug=True)
