from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "SOVA Intelligence Bot is running!"
if __name__ == '__main__':
    app.run(debug=True)