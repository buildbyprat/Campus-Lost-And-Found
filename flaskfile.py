from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

items = []

@app.route('/', methods=['GET','POST'])
def login():

    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "1234":
            session['user'] = username
            return redirect(url_for('home'))

    return render_template("login.html")


@app.route('/home')
def home():

    if 'user' not in session:
        return redirect(url_for('login'))

    return render_template("homepage.html", items=items)


@app.route('/add', methods=['POST'])
def add():

    name = request.form['itemName']
    location = request.form['location']
    description = request.form['description']
    status = request.form['status']

    items.append({
        "name": name,
        "location": location,
        "description": description,
        "status": status
    })

    return redirect(url_for('home'))


@app.route('/logout')
def logout():

    session.pop('user', None)
    return redirect(url_for('login'))


if __name__ == "__main__":
    app.run(debug=True)