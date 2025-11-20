import os
from flask import Flask
import random
from jeeves_quotes import quotes

app = Flask(__name__)
@app.route('/', methods=['GET'])
def home():
    return f"Jeeves and Wooster quote to cheer you up: \"{random.choice(quotes)}\""

if __name__ == '__main__':
    app.run(
        debug=True,
        port=3030, 
        host="0.0.0.0"
        )