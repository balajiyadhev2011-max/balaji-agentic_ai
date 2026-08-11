from fastapi import APIRouter
from fastapi.responses import FileResponse
from api.dependencies import get_agent
from api.schemas import AgentRequest, AgentResponse
from fastapi import BackgroundTasks
import re
import os

router = APIRouter()


@router.post("/agent")
def run_agent(request: AgentRequest, background_tasks: BackgroundTasks):

    agent = get_agent()

    result = agent.run(request.message, background_tasks)

    file_path = None

    match = re.search(
        r"outputs\\.*?\.xlsx",
        result
    )

    if match:
        file_path = match.group(0)


    return AgentResponse(
        status="success",
        message=result,
        file_path=file_path
    )

@router.get("/files/{filename}")
def download_file(filename: str):

    file_path = os.path.join(
        "outputs",
        filename
    )
    print("Downloading:", file_path)


    if os.path.exists(file_path):
        return FileResponse(
            path=file_path,
            filename=filename,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    return {
        "error": "File not found",
        "path": file_path
    }