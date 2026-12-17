from fastapi import FastAPI

app = FastAPI(title="Intelligent OCR Admin", version="0.1.0")


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}
