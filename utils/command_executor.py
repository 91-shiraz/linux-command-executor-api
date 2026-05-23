import subprocess


def execute_command(command: list) -> dict:
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, check=True, timeout=30
        )
        return {
            "success": True,
            "command": " ".join(command),
            "output": result.stdout.strip(),
        }
    except subprocess.CalledProcessError as e:
        return {
            "success": False,
            "command": " ".join(command),
            "error": e.stderr.strip(),
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
