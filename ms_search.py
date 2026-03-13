import zmq
import json

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")
print("Keyword Search Microservice running on port 5555...")

while True:
    message = socket.recv_string()
    request = json.loads(message)
    keyword = request.get("keyword", "").lower()

    filtered = [t for t in request.get("tasks", [])
                if keyword in t.get("title", "").lower() or keyword in t.get("description", "").lower()]

    socket.send_string(json.dumps({"filtered_tasks": filtered}))