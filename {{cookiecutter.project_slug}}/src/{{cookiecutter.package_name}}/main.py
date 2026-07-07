
def greet(name: str) -> None:
    print(f"Hello, {name}!")

def main(argv=None) -> int:
    """主程序入口"""
    greet("world")
    return 0