import time
import uuid

from fastapi import Request


async def logging_middleware(request: Request, call_next):

    request_id = str(uuid.uuid4())

    start_time = time.time()

    print("\n==============================")
    print("Request ID:", request_id)
    print("Method:", request.method)
    print("Path:", request.url.path)

    response = await call_next(request)

    execution_time = time.time() - start_time

    print("Status:", response.status_code)
    print("Execution Time:", round(execution_time, 2), "seconds")
    print("==============================\n")

    return response