import json
import os

FILE = "memory.json"

def load():
    if not os.path.exists(FILE):
        return []
    return json.load(open(FILE, "r"))

def save(data):
    json.dump(data[-10:], open(FILE, "w"))

def add(text):
    data = load()
    data.append(text)
    save(data)

def get():
    return " | ".join(load())