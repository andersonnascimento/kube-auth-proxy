import logging
from fastapi import FastAPI, Header, HTTPException, status, Response
import jwt
from typing import Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

@app.post("/authenticate")
async def authenticate(authorization: Optional[str] = Header(None), response: Response = None):
    """
    Receives a JWT in the Authorization header, decodes its payload, logs it,
    adds user-id, x-auth-apps, and x-auth-groups headers if available,
    and returns a 200 OK response.
    """
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Authorization header is missing",
        )

    parts = authorization.split()

    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header. Must be 'Bearer <token>'",
        )

    token = parts[1]

    try:
        # Decoding without verification as requested.
        # This is insecure and should not be done in a real application.
        payload = jwt.decode(token, options={"verify_signature": False})
        logger.info(f"Decoded JWT payload: {payload}")

        if "email" in payload:
            response.headers["user-id"] = str(payload["email"])
        if "apps" in payload:
            # Assuming 'apps' is a list or comma-separated string
            if isinstance(payload["apps"], list):
                response.headers["x-auth-apps"] = ",".join(map(str, payload["apps"]))
            else:
                response.headers["x-auth-apps"] = str(payload["apps"])
        if "groups" in payload:
            # Assuming 'groups' is a list or comma-separated string
            if isinstance(payload["groups"], list):
                response.headers["x-auth-groups"] = ",".join(map(str, payload["groups"]))
            else:
                response.headers["x-auth-groups"] = str(payload["groups"])

        return {"status": "ok"}
    except jwt.DecodeError as e:
        logger.error(f"Error decoding JWT: {e}")
        raise HTTPException(
            status_code=status.HTTP_4_01_UNAUTHORIZED,
            detail=f"Invalid JWT: {e}",
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
