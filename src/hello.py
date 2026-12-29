from datetime import datetime, timezone


def say_hello(target: str = "EchoesTriage") -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return f"Hello from {target} ({timestamp})"


if __name__ == "__main__":
    print(say_hello())
