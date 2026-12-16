import subprocess
subprocess.run(["docker","compose","stop","db"],check=True)
print("S5 activé : base arrêtée. Relance : docker compose start db")
