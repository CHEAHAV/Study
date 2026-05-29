from tasks import push_sync_task
from config import CENTRAL_API_KEY, CENTRAL_BASE_URL

def sync_to_central(endpoint: str, data: dict, *, module: str, tables: dict, record_count: int):
    push_sync_task.delay(
        endpoint, data, CENTRAL_API_KEY, CENTRAL_BASE_URL,
        module=module,
        tables=tables,
        record_count=record_count
    )
