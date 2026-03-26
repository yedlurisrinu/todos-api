"""
@Author: Srini Yedluri
@Date: 3/22/26
@Time: 5:43 PM
@File: main.py
"""
import json
from pathlib import Path
from fastapi import FastAPI
from todo_item import TodoItem
import logging
app = FastAPI()
path = str(Path(__file__).parent)

logger = logging.getLogger(__name__)

def setup_logging(config_file="logging_config.json"):
    path = str(Path(__file__).parent)
    logger.info(path)
    try:
        with open(path+"/"+config_file) as file_handler:
            config = json.load(file_handler)
        logging.config.dictConfig(config)
    except FileNotFoundError as fe:
        logging.basicConfig(level=logging.INFO)
        print(" exception while loading log config file ", fe)

setup_logging()

@app.get("/health")
def health_check():
    logger.debug(" health check ")
    return {"status": "ok"}

@app.get("/todos")
def get():
    logger.info(" Get Called ")
    return load_tasks()

@app.post("/todos")
def create(task: TodoItem):
    logger.info(" Create Task ")
    global max_id
    tasks = load_tasks()
    max_id += 1
    task.id = max_id
    tasks.append(task.model_dump())
    store_tasks(tasks)
    logger.info(f'Create task is returning tasks from internal API {task}')
    return task.model_dump()

@app.put("/todos/{taskid}")
def update(task: TodoItem):
    logger.info(" got update ")
    tasks = load_tasks()
    update_task = {}
    for t in tasks:
        if task.id == t['id']:
            t['title'] = task.title
            t['description'] = task.description
            t['done'] = task.done
            update_task = t
            break
    store_tasks(tasks)
    logger.info(f'Update task is returning tasks from internal API {update_task}')
    return update_task

@app.delete("/todos/{taskid}")
def delete(taskid):
    tasks = load_tasks()
    to_be_removed = {}
    for t in tasks:
        if int(taskid) == int(t['id']):
            to_be_removed = t
            break

    if to_be_removed:
        tasks.remove(to_be_removed)
        store_tasks(tasks)

def load_tasks():
    tasks = [{}]
    try:
        with open(path+"/todos.json") as fl:
            tasks = json.load(fl)
    except Exception as e:
        logger.info(f" Exception while loading task file {e}", exc_info=True)
    return tasks

def store_tasks(tasks: list[dict]):
    try:
        with open(path+"/todos.json", "w+") as fp:
            json.dump(tasks, fp)
    except Exception as e:
        logger.info(f" Exception while writing file to disk {e}", exc_info=True)

max_id = max([int(task['id']) for task in load_tasks()])
