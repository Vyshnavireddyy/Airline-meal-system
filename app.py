from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# LOGIN PAGE
@app.route('/')
def login():
    return render_template('login.html')

# SIGNUP PAGE
@app.route('/signup')
def signup():
    return render_template('signup.html')

# CREATE USER
@app.route('/create_user', methods=['POST'])
def create_user():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("INSERT INTO users VALUES (?,?)", (username, password))
    conn.commit()
    conn.close()

    return redirect('/')

# LOGIN CHECK
@app.route('/login', methods=['POST'])
def check_login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cur.fetchone()
    conn.close()

    if user:
        return render_template('dashboard.html', username=username)
    else:
        return "Invalid Login 😒"

# SELECT AIRLINE
@app.route('/dashboard', methods=['POST'])
def dashboard():
    airline = request.form['airline']
    return render_template('booking.html', airline=airline)

# BOOKING
@app.route('/book', methods=['POST'])
def book():
    username = request.form['username']
    airline = request.form['airline']
    flight = request.form['flight']
    checkin_id = request.form['checkin']
    meal = request.form['meal']
    drink = request.form['drink']
    time = request.form['time']

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("INSERT INTO bookings VALUES (?,?,?,?,?,?,?)",
                (username, airline, flight, checkin_id, meal, drink, time))

    conn.commit()
    conn.close()

    return render_template('success.html')


if __name__ == '__main__':
    app.run(debug=True)