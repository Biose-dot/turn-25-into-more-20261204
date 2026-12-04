import os

ENTRY = "Buy 50 thrift-store picture frames for $0.50 each at Goodwill on Monday, sell the 49 ugly ones as 'vintage' on Facebook Marketplace for $3 each by Friday, and keep the one hiding a signed 1987 baseball card worth $200."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
