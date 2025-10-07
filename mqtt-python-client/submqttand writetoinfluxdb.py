#https://www.emqx.com/en/blog/how-to-use-mqtt-in-python

import random
from paho.mqtt import client as mqtt
import influxdb_client,os,time
from influxdb_client import InfluxDBClient,Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS

#not sure how we connect without username and password here

broker = 'localhost'
port = 1883
topic_pressure="esp32/bme280/pressure"
topic_temperature="esp32/bme280/temperature"
topic_python= "python/mqtt"
#topic = "mqttx/simulate/#"
# Generate a Client ID with the subscribe prefix.
client_id = f'subscribe-{random.randint(0, 100)}'
#username = 'admin'
#password = 'public'
#this python uses a callback function ..a function to run on client side after connection
#here we use the -> to define what object is returned here it is a mqtt client

#token = os.getenv("INFLUXDB_TOKEN")
#token='yphq2DTzvV-7kAb8Q3l4XQMAbIiR8eqmZui91FTgNF4BhFmN8_HNuKobjy2YqgHL6wbDK4BdLwM1WY-8lJqsWw=='
token='mwnwd0z40zEfdUlCkNMnSmCuOR846bz3ZsCTxDOLIr17jqKaFCLDXVpivm7ZoEQWpD00AOaQRXiwTELnGXmesQ=='
print(token)
org = "emqx"
url = "http://localhost:8086"
bucket = "iot_data"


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


def subscribe_temp(client: mqtt):
    def on_message_temp(client, userdata, msg):
        print(f"Received `{msg.payload.decode()}` from `{msg.topic}` topic")
        valuefromsensor = float(msg.payload.decode())
        clientdbwrite = InfluxDBClient(url=url, token=token, org=org)
        # Write script
        write_api = clientdbwrite.write_api(write_options=SYNCHRONOUS)
        p = influxdb_client.Point("my_temp_measurement").tag("location", "kitchen").field("newtemperature", valuefromsensor)
        write_api.write(bucket=bucket, org=org, record=p)
        print(valuefromsensor)

    client.subscribe(topic_temperature)
    client.on_message = on_message_temp

def subscribe_press(client: mqtt):
    def on_message_press(client, userdata, msg):
        print(f"Received `{msg.payload.decode()}` from `{msg.topic}` topic")
        valuefromsensor = float(msg.payload.decode())
        clientdbwrite = InfluxDBClient(url=url, token=token, org=org)
        # Write script
        write_api = clientdbwrite.write_api(write_options=SYNCHRONOUS)
        p = influxdb_client.Point("my_temp_measurement").tag("location", "kitchen").field("newtemperature",valuefromsensor)
        write_api.write(bucket=bucket, org=org, record=p)
        print(valuefromsensor)

    client.subscribe(topic_pressure)
    client.on_message = on_message_press


def subscribe_topicpython(client: mqtt):
    def on_message_topicpython(client, userdata, msg):
        print(f"Received `{msg.payload.decode()}` from `{msg.topic}` topic")
        valuefromsensor = str(msg.payload.decode())
        clientdbwrite = InfluxDBClient(url=url, token=token, org=org)
        # Write script
        write_api = clientdbwrite.write_api(write_options=SYNCHRONOUS)
        p = influxdb_client.Point("my_temp_measurement").tag("location", "kitchen").field("newtemperature",valuefromsensor)
        print(p)
        write_api.write(bucket=bucket, org=org, record=p)
        print(valuefromsensor)

    client.subscribe(topic_python)
    client.on_message = on_message_topicpython


#i need to write to the influxdb - see influxdbclient directory for influxdb python client
#try to use a influxdb client to write to it


def run():
    client = connect_mqtt()
    #subscribe_press(client)
    #subscribe_temp(client)
    subscribe_topicpython(client)
    client.loop_forever()


if __name__ == '__main__':
    run()