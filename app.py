# app.py
"""Flask backend that prints a hello message and serves a greeting endpoint."""

from flask import Flask, jsonify

app = Flask(__name__)

# Provided code snippet
print("Hello, World!")

@app.route('/greet')
def greet():
    return "Hello from Flask!"

if __name__ == '__main__':
    app.run(debug=True)