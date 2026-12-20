From fastapi import FastAPI
app= FastAPI()

@app.get("/")
def root :
    return {"HEllo","WOrld!"}