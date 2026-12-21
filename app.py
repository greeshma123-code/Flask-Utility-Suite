from flask import Flask

app=Flask(__name__)
@app.route('/WELCOME')
def WELCOME():
    return f"<center><h1>WELCOME TO FLASK</h1></center>"
if __name__ == '__main__' :
    app.run(debug=True)
