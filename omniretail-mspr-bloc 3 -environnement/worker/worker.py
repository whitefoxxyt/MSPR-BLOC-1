import os, time, logging
from pathlib import Path
import psycopg

DB = os.environ["DATABASE_URL"]
LOGDIR = Path(os.getenv("LOG_DIR", "/logs"))
SHARED = Path(os.getenv("SHARED_DIR", "/shared"))
LOGDIR.mkdir(parents=True, exist_ok=True)
SHARED.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOGDIR / "worker.log"), logging.StreamHandler()],
)
log = logging.getLogger("sync-worker")
n = 0

while True:
    n += 1
    batch = 78000 + n
    try:
        with psycopg.connect(DB, connect_timeout=3) as c:
            c.execute("select 1").fetchone()
    except Exception as exc:
        log.error("batch=%s status=DB_UNAVAILABLE processed=0 error=%s", batch, type(exc).__name__)
        time.sleep(15)
        continue

    if (SHARED / "partial_failure.flag").exists():
        log.error("batch=%s status=PARTIAL_FAILURE rejected=27 processed=1842 retry_policy=NONE", batch)
    elif (SHARED / "stock_delay.flag").exists():
        log.warning("batch=%s status=COMPLETED_WITH_WARNINGS event_age=00:18:03", batch)
    else:
        log.info("batch=%s status=SUCCESS processed=1896", batch)
    time.sleep(15)
