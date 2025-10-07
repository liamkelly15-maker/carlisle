container_name = f"mosquitto_{work_order_id}"

    # Start a Mosquitto container with WebSocket and TCP ports exposed
    container = client.containers.run(
        "eclipse-mosquitto",
        name=container_name,
        detach=True,
        ports={
            "1883/tcp": docker_tcp_port,  # Let Docker assign random host port
            "9001/tcp": docker_ws_port  # WebSocket port
        },
        volumes={
            "/run/desktop/mnt/host/C/Users/liamk/javascriptprojects/carlsile/mosquitto/config/mosquitto.conf": {'bind': '/mosquitto/config', 'mode': 'rw'}
        },
        restart_policy={"Name": "unless-stopped"})

    print(f"✅ Started Mosquitto for Work Order {work_order_id}: {container.short_id}")
    return container