from fastapi import FastAPI, Request
import datetime

app = FastAPI()

posts: list[dict] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "My first post",
        "content": "My first post content",
        "date_posted": datetime.datetime.now(),
    },
    {
        "id": 2,
        "author": "John Doe",
        "title": "My second post",
        "content": "My second post content",
        "date_posted": datetime.datetime.now(),
    }
]

@app.get("/")
def home():
    return {"Hello": "World world!"}

@app.get("/posts")
def get_posts():
    return posts
