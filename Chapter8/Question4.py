from os import name
from flask import Flask

app = Flask(name)

@app.route('/hello')
def hello():
    return "Hello, Advanced Python!"

if name == "main":
    app.run(debug=True)