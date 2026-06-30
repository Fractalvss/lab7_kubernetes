import redis
from flask import Flask
import socket

app = Flask(__name__)
cache = redis.Redis(host='redis-service', port=6379)

def get_hit_count():
    return cache.incr('hits')

@app.route('/')
def hello():
    count = get_hit_count()
    hostname = socket.gethostname()
    return f'Hello from V2! Seen {count} times. Pod: {hostname}\n'
