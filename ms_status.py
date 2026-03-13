import zmq
import json

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5556")
print("Active Status Microservice running on port 5556...")

while True:
    message = socket.recv_string()
    tasks = json.loads(message).get("tasks", [])

    active_count = sum(1 for t in tasks if t.get("status", "Active") == "Active")
    socket.send_string(json.dumps({"message": f"You have {active_count} tasks active"}))