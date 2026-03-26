"""
@Author: Srini Yedluri
@Date: 3/22/26
@Time: 5:50 PM
@File: todo_item.py
"""
from pydantic import BaseModel

class TodoItem(BaseModel):
    id: int
    title: str
    done: bool
    description: str
