import time
from dotenv import load_dotenv
import redis
import random
import os

load_dotenv()
queue_name = os.environ["QUEUE_NAME"]

r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,  # returns strings instead of bytes
)

print("Enqueuing values...")
while True:
    random_value = random.randint(1, 1000)
    r.rpush(queue_name, random_value)
    print(f"Enqueued value: {random_value}")
    time.sleep(1)
