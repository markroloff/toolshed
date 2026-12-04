import os


def main() -> None:
    if "TOOLSHED_OWNER" in os.environ:
        print(f"Toolshed is ready, {os.environ.get('TOOLSHED_OWNER')}")
    else:
        print("Toolshed is ready, neighbor")
