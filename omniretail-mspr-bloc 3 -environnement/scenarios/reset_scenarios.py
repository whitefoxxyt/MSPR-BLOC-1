from pathlib import Path
p=Path(__file__).resolve().parents[1]/"shared"
for f in p.glob("*.flag"): f.unlink()
print("Scénarios S1 à S4 désactivés.")
