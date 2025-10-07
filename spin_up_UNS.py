import docker
import time

client = docker.from_env()

portlist=[1,2,3,4,5,6,7,8,9]

docker_ws_port=9000+portlist[0]
print(docker_ws_port)


def start_mosquitto_container(work_order_id,docker_ws_port,docker_tcp_port):
    #config_path = "/run/desktop/mnt/host/c/Users/liamk/javascriptprojects/carlsile/mosquitto/config/mosquitto.conf"
    config_path = "/home/liam/carlsile/mosquitto/config/mosquitto.conf"

    container_name = f"mosquitto_{work_order_id}"

    container = client.containers.run(
        "eclipse-mosquitto",
        name=container_name,
        detach=True,
        ports={
            "1883/tcp": docker_tcp_port,
            "9001/tcp": docker_ws_port
        },
        volumes={
            config_path: {
                "bind": "/mosquitto/config/mosquitto.conf",
                "mode": "rw"
            }
        },
        command=["mosquitto", "-c", "/mosquitto/config/mosquitto.conf"]
    )
    print(f"✅ Started Mosquitto for Work Order {work_order_id}: {container.short_id}")
    return container




def stop_mosquitto_container(work_order_id):
    container_name = f"mosquitto_{work_order_id}"
    try:
        container = client.containers.get(container_name)
        container.stop()
        container.remove()
        print(f"🛑 Stopped and removed container: {container_name}")
    except docker.errors.NotFound:
        print(f"⚠️ Container {container_name} not found.")

# Example usage:
#start_mosquitto_container("WO1234")

#after 5 min stop
#time.sleep(300)
#stop_mosquitto_container("WO1234")