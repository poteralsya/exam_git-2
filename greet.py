def greet(name: str) -> str:
    if not name or not name.strip():
        return "Привет, гость!"
    return f"Привет, {name}!"

if name == "main":
    print(greet("Иван"))
    print(greet(""))
