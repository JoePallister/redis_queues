import time
import redis
from dotenv import load_dotenv
import os

load_dotenv()

queue_name = os.environ["QUEUE_NAME"]

r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,  # returns strings instead of bytes
)

print("Dequeuing values...")
while True:
    result = r.blpop(queue_name)
    queue, value = result

    print(f"Dequeued value: {value}")
    time.sleep(1)
