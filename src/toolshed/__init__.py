import os


def main() -> None:
    py_ver = os.sys.version.split()[0]
    if "TOOLSHED_OWNER" in os.environ:
        print(f"Toolshed is ready, {os.environ.get('TOOLSHED_OWNER')}. Running Python {py_ver}")
    else:
        print(f"Toolshed is ready, neighbor. Running Python {py_ver}")
