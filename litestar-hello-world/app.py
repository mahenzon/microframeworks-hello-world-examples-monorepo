from litestar import Litestar, get


@get("/")
async def hello_world(
    name: str = "World",
) -> dict[str, str]:
    return {
        "message": f"Hello, {name}!",
        "source": "Litestar-Hello-World",
    }


app = Litestar([hello_world])
