from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "Alice", "age": 30},
    2: {"name": "Bob", "age": 25},
    3: {"name": "Charlie", "age": 35}
}

class User(BaseModel):
    name: str
    age: int
    
#put method to UPDATE user information
@app.put("/user_update/{user_id}")
def user_update(user_id:int, user: User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        return {"message": "User updated successfully", "user": user_db[user_id]}
    else:
        return {"error": "User not found"}
    
#delete method to DELETE user information
@app.delete("/user_delete/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"error": "User not found"}
    
print(user_db)