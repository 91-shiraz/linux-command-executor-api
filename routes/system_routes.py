from fastapi import APIRouter
from utils.command_executor import execute_command

router = APIRouter(
    prefix="/system",
    tags=["System Commands"]
)

@router.get("/uptime")
def get_uptime():
    return execute_command(["uptime"])

@router.get("/disk")
def get_disk_space():
    return execute_command(["df", "-h"])

@router.get("/memory")
def get_memory_info():
    return execute_command(["free", "m"])

@router.get("/user")
def get_current_user():
    return execute_command(["whoami"])