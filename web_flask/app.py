from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
@app.route("/<var1>")
def index(var1=None):
    return render_template('index.j2', var1=var1)