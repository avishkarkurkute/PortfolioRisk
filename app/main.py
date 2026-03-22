from fastapi import FastAPI

app = FastAPI(title="Portfolio Analytics API")

@app.get("/")
def read_root():
    return {"message": "Welcome to Portfolio Analytics API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)