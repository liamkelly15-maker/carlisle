#https://www.emqx.com/en/blog/how-to-use-mqtt-in-python
import random
import time

import paho.mqtt.client as mqtt
#from paho.mqtt import client as mqtt_client

#the emqx broker is listening for mqtt on localhost:1883
broker = 'localhost'
port = 1883
#topic="mqqtx/simulate/"
topic = "Factory/Area2/ERP/Work-Order"
# Generate a Client ID with the publish prefix.
client_id = f'publish-{random.randint(0, 1000)}'
# username = 'emqx'
# password = 'public'

def connect_mqtt(port):
    def on_connect(self,client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT Broker!")
        else:
            print("Failed to connect, return code %d\n", rc)

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    # client.username_pw_set(username, password)
    client.on_connect = on_connect
    client.connect('localhost', port)
    return client


def publish(client, wo, topic):

    time.sleep(1)

    result = client.publish(topic, wo)

    status = result[0]
    if status == 0:
        print(f"Sent `{wo}` to topic `{topic}`")
    else:
        print(f"Failed to send message to topic {topic}")



#def run():
#    client = connect_mqtt()
#    client.loop_start()
#    publish(client)
#    client.loop_stop()


#if __name__ == '__main__':
#    run()