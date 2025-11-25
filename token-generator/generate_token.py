import jwt
import time
import datetime

def generate_jwt():
    """
    Generates a JWT token.
    """
    # IMPORTANT: In a real application, this secret key should be stored securely
    # and not hardcoded. For example, in an environment variable.
    secret_key = "your-super-secret-key"

    # Token payload
    payload = {
        "sub": "1234567890",
        "name": "John Doe",
        "email": 'john.doe@example.com',
        "apps": ['prime', 'quil'],
        "groups": ['prime-group'],
        "iat": datetime.datetime.now(),
        "exp": datetime.datetime.now() + datetime.timedelta(hours=1)
    }

    # Generate the JWT
    encoded_jwt = jwt.encode(payload, secret_key, algorithm="HS256")

    print("Generated JWT:")
    print(encoded_jwt)

if __name__ == "__main__":
    generate_jwt()
