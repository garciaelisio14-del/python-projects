import uvicorn

if __name__ == "__main__":
    uvicorn.run("main:app", localhost="0.0.0.0", port=8000, reload=True)