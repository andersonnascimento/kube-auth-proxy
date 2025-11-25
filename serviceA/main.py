import logging
from fastapi import FastAPI, Request
from typing import Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

@app.get("/sample")
async def sample(request: Request):
    logger.info('sample was called')
    logger.info(f"Headers: {request.headers}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
