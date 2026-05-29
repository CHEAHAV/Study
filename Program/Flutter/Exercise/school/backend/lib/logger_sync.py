import os
import json
from datetime import datetime

LOG_DIR = "log/sync"
os.makedirs(LOG_DIR, exist_ok=True)

def write_sync_log(
    module: str,
    tables: dict,
    record_count: int,
    status: str,
    error: str = None,
    attempt: int = 1,
    task_id: str = None,
    duration: float = None
):
    log_filename = f"sds_sync_{datetime.now().strftime('%Y%m%d')}.log"
    log_path = os.path.join(LOG_DIR, log_filename)
    entry = {
        "timestamp": datetime.now().isoformat(),
        "module": module,
        "tables": tables,
        "table_count": len(tables),
        "record_count": record_count,
        "status": status,
        "attempt": attempt,
        "task_id": task_id,
        "duration": duration,
        "error": error,
    }

    with open(log_path, "a") as f:
        f.write(json.dumps(entry) + "\n")