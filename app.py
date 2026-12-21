from flask import Flask, render_template

app=Flask(__name__)
@app.route('/WELCOME')
def WELCOME():
    return f"<center><h1>WELCOME TO FLASK</h1></center>"
@app.route('/')
def home():
    return render_template('home.html')

if __name__ == '__main__' :
    app.run(debug=True)
