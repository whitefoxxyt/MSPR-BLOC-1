from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import psycopg, os, time, logging, json
from pathlib import Path
from datetime import datetime

DB = os.environ["DATABASE_URL"]
SHARED = Path(os.getenv("SHARED_DIR", "/shared"))
LOGDIR = Path(os.getenv("LOG_DIR", "/logs"))
SHARED.mkdir(parents=True, exist_ok=True)
LOGDIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOGDIR / "api.log"), logging.StreamHandler()],
)
log = logging.getLogger("omni-api")
app = FastAPI(title="Omniretail Demo API", version="2.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

class OrderIn(BaseModel):
    customer_id: str
    sku: str
    quantity: int = 1

def flag(name):
    return (SHARED / name).exists()

def conn():
    return psycopg.connect(DB)

@app.get("/health")
def health():
    """Liveness: le processus API répond."""
    return {"status": "OK", "service": "omni-api", "time": datetime.utcnow().isoformat() + "Z"}

@app.get("/ready")
def ready():
    """Readiness: l'API peut joindre PostgreSQL et exécuter une requête simple."""
    try:
        with conn() as c:
            c.execute("select 1").fetchone()
        return {"status": "READY", "service": "omni-api", "database": "UP"}
    except Exception as exc:
        log.error("readiness_failed database=DOWN error=%s", type(exc).__name__)
        raise HTTPException(status_code=503, detail="database unavailable")

@app.get("/products")
def products():
    with conn() as c:
        return c.execute("select sku,product_name,price_b2c,active from products order by sku").fetchall()

@app.get("/products/{sku}")
def product(sku: str):
    with conn() as c:
        r = c.execute("select sku,product_name,price_b2c,price_b2b,active from products where sku=%s", (sku,)).fetchone()
    if not r:
        raise HTTPException(404, "unknown sku")
    return r

@app.get("/stocks/{sku}")
def stock(sku: str):
    if flag("latency.flag"):
        time.sleep(4.5)
    with conn() as c:
        r = c.execute("select sku,physical_stock,reserved_stock,available_stock from stocks where sku=%s", (sku,)).fetchone()
    if not r:
        raise HTTPException(404, "unknown sku")
    d = {"sku": r[0], "physical_stock": r[1], "reserved_stock": r[2], "available_stock": r[3]}
    if flag("stock_delay.flag") and sku == "OC-88421":
        d["available_stock"] = 31
        log.warning("stale availability sku=%s source_age=00:18:03", sku)
    return d

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    if flag("latency.flag"):
        time.sleep(4.5)
    with conn() as c:
        r = c.execute(
            "select order_id,customer_id,sku,quantity,status,payment_status from orders where order_id=%s",
            (order_id,),
        ).fetchone()
    if not r:
        raise HTTPException(404, "unknown order")
    return {"order_id": r[0], "customer_id": r[1], "sku": r[2], "quantity": r[3], "status": r[4], "payment_status": r[5]}

@app.post("/orders")
def create_order(o: OrderIn):
    with conn() as c:
        stock = c.execute("select available_stock from stocks where sku=%s", (o.sku,)).fetchone()
        if not stock:
            raise HTTPException(404, "unknown sku")
        visible = 31 if flag("stock_delay.flag") and o.sku == "OC-88421" else stock[0]
        status = "CONFIRMED" if visible >= o.quantity else "REJECTED"
        oid = "DEMO-" + datetime.utcnow().strftime("%H%M%S%f")
        c.execute("insert into orders values(%s,%s,%s,%s,%s,%s)", (oid, o.customer_id, o.sku, o.quantity, status, "PAID"))
        c.commit()
    if flag("verbose_logs.flag"):
        log.info('request route=/orders customer_email="demo.client@example.test" payload=%s', json.dumps(o.model_dump()))
    else:
        log.info("order_created id=%s customer=%s sku=%s qty=%s status=%s", oid, o.customer_id, o.sku, o.quantity, status)
    return {"order_id": oid, "status": status, "visible_stock": visible}

@app.get("/sav/{case_id}")
def sav(case_id: str):
    with conn() as c:
        r = c.execute("select case_id,customer_id,subject,status from sav_cases where case_id=%s", (case_id,)).fetchone()
    if not r:
        raise HTTPException(404, "unknown case")
    if flag("verbose_logs.flag"):
        log.info('sav_read case=%s customer_email="lea.martin@example.test"', case_id)
    return {"case_id": r[0], "customer_id": r[1], "subject": r[2], "status": r[3]}
