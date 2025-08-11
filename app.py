from flask import Flask
from ddtrace import patch_all

patch_all()
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello from Flask with Datadog APM!"
