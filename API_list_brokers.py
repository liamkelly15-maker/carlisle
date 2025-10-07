from flask import Flask, jsonify
import docker
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
client = docker.from_env()


@app.route("/brokers")
def list_brokers():
    containers = client.containers.list(filters={"name": "mosquitto_"})
    brokers = []

    for c in containers:
        ports = c.attrs["NetworkSettings"]["Ports"]
        ws_port_info = ports.get("9001/tcp")  # Looking for exposed WebSocket port

        if ws_port_info:
            host_port = ws_port_info[0]["HostPort"]
            brokers.append({
                "port": int(host_port)
            })

    return jsonify(brokers)  # Returns valid JSON with proper content-type


if __name__ == "__main__":
    app.run(host='0.0.0.0',port=5001)