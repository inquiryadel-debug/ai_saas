from fastapi import FastAPI
import psutil

app = FastAPI()

@app.get("/")
def home():
    return {"status": "working"}

@app.get("/metrics")
def metrics(company: str = "test"):
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent

    waste = max(0, (cpu - 50 + ram - 60) / 2)
    cost = (waste / 100) * 10

    return {
        "company": company,
        "cpu": cpu,
        "ram": ram,
        "waste": waste,
        "cost": cost
    }