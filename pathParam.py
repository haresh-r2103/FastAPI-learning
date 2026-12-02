# phase path parameters



from enum import StrEnum

from fastapi import FastAPI


app = FastAPI()


class ModelName(StrEnum):
    haresh = "haresh"
    barath = "barath"
    anurag = "anurag"
    other = "other"

@app.get("/users/me")
async def read_user():
    return {"user_id": "the current user"}

@app.get("/users/{user_id}")
async def read_item(user_id: int):
    return {"user_id": user_id}


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):

    if model_name == ModelName.anurag:
        return {"model_name" : model_name, "message" : "Gaaju thailee💦"}
    elif model_name == ModelName.barath:
        return {"model_name" : model_name, "message" : "Punda Mavan😩"}
    elif model_name == ModelName.haresh:
        return {"model_name" : model_name, "message" : "The 🐐"}
    else:
        return {"model_name" : model_name, "message" : "Enaku oru mairum therla"}
        


    