def todo_helper(todo)->dict:
    return {
        "name": todo.get("name"),
        "iscompleleted": todo.get("iscompleleted"),
    }
