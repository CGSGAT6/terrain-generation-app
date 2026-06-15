from filepath import OUTPUT_DIR
from .generator import Generator


def demo():
    gen = Generator()
    land = gen.generate()
    out = OUTPUT_DIR / "demo_landscape"
    land.save(out)
    print(f"Landscape saved to {out.resolve()}")


if __name__ == "__main__":
    demo()
