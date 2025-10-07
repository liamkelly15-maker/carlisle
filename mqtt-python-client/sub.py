#https://www.emqx.com/en/blog/how-to-use-mqtt-in-python

import random

from paho.mqtt import client as mqtt

#not sure how we connect without username and password here

broker = 'localhost'
port = 1883
topic_pressure="esp32/bme280/pressure"
topic_temperature="esp32/bme280/temperature"
topic= "python/mqtt"
#topic = "mqttx/simulate/#"
# Generate a Client ID with the subscribe prefix.
client_id = f'subscribe-{random.randint(0, 100)}'
#username = 'admin'
#password = 'public'
#this python uses a callback function ..a function to run on client side after connection
#here we use the -> to define what object is returned here it is a mqtt client

def connect_mqtt() -> mqtt:
    def on_connect(self,client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT Broker!")
        else:
            print("Failed to connect, return code %d\n", rc)

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    #client.username_pw_set(username, password)
    #the on_connect method = the method used on callback after connection to broker
    client.on_connect = on_connect
    client.connect(broker, port)
    return client


def subscribe(client: mqtt):
    def on_message(client, userdata, msg):
        print(f"Received `{msg.payload.decode()}` from `{msg.topic}` topic")

    client.subscribe(topic_pressure)
    client.on_message = on_message

    client.subscribe(topic_temperature)
    client.on_message = on_message


#i need to write to the influxdb - see influxdbclient directory for influxdb python client
#try to use a influxdb client to write to it







def run():
    client = connect_mqtt()
    subscribe(client)
    client.loop_forever()


if __name__ == '__main__':
    run()