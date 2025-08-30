import importlib.metadata

packages = [
    "langchain",
    "langchain_core",
    "python-dotenv"
]

def get_lib_version(lib_name):
    try:
        return importlib.metadata.version(lib_name)
    except Exception as e:
        return str(e)

for package in packages:
    print(f"{package}: {get_lib_version(package)}")
