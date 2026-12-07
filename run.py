from pathlib import Path


if __name__ == "__main__":
    output = Path(__file__).resolve().with_name("output.text")
    output.write_text("hello world\n", encoding="utf-8")
