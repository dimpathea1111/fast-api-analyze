


# from fastapi import FastAPI 

# app = FastAPI()


from fastapi import FastAPI
from pydantic import BaseModel

# create fastapi application 
app = FastAPI(title="Fast API", )

class UserUpdateRequest(BaseModel):
    name:str
    gender:str
    position:str|None

# create first api endpoint 
@app.get("/")
def hello_world():
    return {
        'message': 'First day of fast api'
    }

# @app.post('/users')
# def create_users(name, gender, position):
#     return{
#         "name": name,
#         "gender": gender,
#         "position": position
#     }

@app.post('/users')
def create_users(users: UserUpdateRequest):
    return{
         "name": users.name,
        "gender": users.gender,
        "position": users.position
    }

@app.put('/users/{id}')
def update_users_by_id(id:int, users_update_request):
    if id ==1:
        return{
            "name": users_update_request.name,
            "gender": users_update_request.gender,
            "position": users_update_request.position
        }
    else:
        return f'UserID {id} is not found!'
