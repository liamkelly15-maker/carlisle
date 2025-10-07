import random
import psycopg2
from spin_up_UNS import *
from pubwo import *
import time
from datetime import datetime

# Generate random 4-digit number and letter
def generate_code():
    number = random.randint(1000, 9999)
    letter = random.choice(['a', 'b', 'c', 'd'])
    return number, letter

# Connect and insert into PostgreSQL
def issue_wo_to_db():
    try:
        conn = psycopg2.connect(
            dbname="imr_data",
            user="admin",
            password="adminpass",
            host="localhost",  # Use "db" if inside Docker
            port="5432"
        )
        cur = conn.cursor()

        work_order_id, letter = generate_code()
        print(work_order_id)
        cur.execute(
            'INSERT INTO "ERP_workorders" (wo_num, wo_type) VALUES (%s, %s);',
            (work_order_id, letter)
        )
        conn.commit()
        print(f"✅ Inserted: {work_order_id}-{letter}")

        return work_order_id


    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()

# Run it
if __name__ == "__main__":
    portlist = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    wolist=[1,2]

    for i in wolist:
        work_order_id=issue_wo_to_db()
        docker_ws_port = 9000 + portlist[0]
        docker_tcp_port = 1882 + portlist[0]
        start_mosquitto_container(work_order_id,docker_ws_port,docker_tcp_port)
        #pub to this broker
        topic = "Factory/Area/ERP/Work-Order"
        client = connect_mqtt(docker_tcp_port)
        publish(client,work_order_id,topic)
        del portlist[0]
        print(portlist)
        #time.sleep(300)
    #stop_mosquitto_container("WO1234")
    #portlist.pop[0]
    #print(porlist)




