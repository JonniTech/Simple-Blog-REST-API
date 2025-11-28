from fastapi import FastAPI


app = FastAPI(
    title="Simple Blog API",
    description="A simple API for a blogging platform",
    version="1.0.0",
)


@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}