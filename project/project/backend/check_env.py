import sys
print("Python version:", sys.version)
print("Python path:", sys.path)

try:
    import fastapi
    print("FastAPI installed:", fastapi.__version__)
except ImportError:
    print("FastAPI not installed")

try:
    import uvicorn
    print("Uvicorn installed:", uvicorn.__version__)
except ImportError:
    print("Uvicorn not installed")

try:
    import pydantic
    print("Pydantic installed:", pydantic.__version__)
except ImportError:
    print("Pydantic not installed")
