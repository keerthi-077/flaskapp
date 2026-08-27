from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
        <head>
        <body>
          <h1> hello Rgukt </h1>
        </body>
        </head>
    </html>"""    


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
