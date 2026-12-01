try:
    import jose
    print("jose ok")
except ImportError as e:
    print(f"jose missing: {e}")

try:
    import fastapi
    print("fastapi ok")
except ImportError as e:
    print(f"fastapi missing: {e}")