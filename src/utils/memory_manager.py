import psutil


def get_memory_info():
    memory = psutil.virtual_memory()

    return {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "used_percent": memory.percent
    }


def check_memory(required_gb=2):
    memory = get_memory_info()

    return memory["available_gb"] >= required_gb
