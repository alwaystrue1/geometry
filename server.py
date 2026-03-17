from flask import Flask, send_from_directory, request

app = Flask(__name__)

@app.route('/')
def home():
    return send_from_directory("build/web", "gamemaker.html")
if __name__ == '__main__':
    app.run(port=8080)
