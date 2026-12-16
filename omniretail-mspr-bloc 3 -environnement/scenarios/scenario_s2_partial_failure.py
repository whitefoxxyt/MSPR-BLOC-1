from pathlib import Path
p=Path(__file__).resolve().parents[1]/"shared"/"partial_failure.flag"
p.parent.mkdir(exist_ok=True)
p.write_text("enabled\n",encoding="utf-8")
print("S2 activé : échec partiel du worker.")
