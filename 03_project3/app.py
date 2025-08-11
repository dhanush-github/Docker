from flask import Flask
import requests
import os

app = Flask(__name__)

@app.route('/')
def check_docker_network():
    HOST_CONTAINER_NAME = os.environ.get('HOST_CONTAINER_NAME')
    api_url = f"http://{HOST_CONTAINER_NAME}:5000"
    response = requests.get(api_url)
    return response.text + " Plus this line."

if __name__ == '__main__':
    app.run(debug=True, port=5000, host="0.0.0.0")