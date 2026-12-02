# To run fastapi : uv run fastapi dev


from fastapi import FastAPI


app = FastAPI() # Is an instance of FastAPI (Class)


# @ --> refers to a decorator 

@app.get("/") # "/" --> Refers to route / endpoint
async def root():  # this func will be called whenever it recieves a req to the URL "/" using a GET operation
    return {"message": "Hello World"}

# Here when we start the server the uvicorn acts as a server on lap
# Fastapi handles the req and response part


    

