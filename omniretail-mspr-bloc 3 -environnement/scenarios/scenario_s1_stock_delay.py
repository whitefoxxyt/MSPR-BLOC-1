from pathlib import Path
p=Path(__file__).resolve().parents[1]/"shared"/"stock_delay.flag"
p.parent.mkdir(exist_ok=True)
p.write_text("enabled\n",encoding="utf-8")
print("S1 activé : décalage de disponibilité.")
