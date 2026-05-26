def linea():
    print("─" * 45)

def titulo(texto):
    linea()
    print(f"  {texto}")
    linea()

def ok(texto):
    print(f"  ✔  {texto}")

def error(texto):
    print(f"  ✘  {texto}")