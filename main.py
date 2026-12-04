# Entry for make.fun "Turn $25 Into More in 7 Days": strategy to turn $25 into more in 7 days by buying thrift-store picture frames cheaply, reselling most of them as vintage, and keeping the one valuable find.
import os

ENTRY = "Buy 50 thrift-store picture frames for $0.50 each at Goodwill on Monday, sell the 49 ugly ones as 'vintage' on Facebook Marketplace for $3 each by Friday, and keep the one hiding a signed 1987 baseball card worth $200."


# The program writes entry.txt into the directory named by MAKEFUN_OUTPUT_DIR (falling back to /output), creating that directory if needed, then writes the ENTRY text to the file.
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
