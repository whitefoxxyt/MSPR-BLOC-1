from urllib.request import urlopen
import sys

checks = [
    ("health", "http://localhost:8000/health"),
    ("ready", "http://localhost:8000/ready"),
    ("products", "http://localhost:8000/products"),
    ("stock", "http://localhost:8000/stocks/OC-88421"),
    ("frontend", "http://localhost:8080"),
]
failed = []
for name, url in checks:
    try:
        with urlopen(url, timeout=5) as r:
            body = r.read(300)
            print(f"[OK] {name}: HTTP {r.status} {body[:120]!r}")
    except Exception as e:
        failed.append((name, str(e)))
        print(f"[FAIL] {name}: {e}")
if failed:
    sys.exit(1)
print("Vérification de démarrage V2 réussie.")
