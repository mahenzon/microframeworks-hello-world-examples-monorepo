from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello_world(name: str = "World"):
    return {
        "message": f"Hello, {name}!",
        "source": "FastAPI-Hello-World",
    }
