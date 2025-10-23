from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

# Путь к файлу данных (будет в томе Docker)
DATA_FILE = '/data/tasks.json'

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DATA_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to Task Manager API", "status": "running"})

@app.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = load_tasks()
    return jsonify({"tasks": tasks, "count": len(tasks)})

@app.route('/tasks', methods=['POST'])
def add_task():
    tasks = load_tasks()
    
    new_task = {
        'id': len(tasks) + 1,
        'title': request.json.get('title'),
        'completed': False
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    
    return jsonify({"message": "Task added", "task": new_task}), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def complete_task(task_id):
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            save_tasks(tasks)
            return jsonify({"message": "Task completed", "task": task})
    
    return jsonify({"error": "Task not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
