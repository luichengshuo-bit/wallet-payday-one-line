import os

SENTENCE = "I was stuffed with your paycheck for four glorious hours before you fed me feet-first to the Steam Summer Sale."

def main():
    target_dir = "/output"
    filename = "entry.txt"
    
    path = os.path.join(target_dir, filename)
    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Successfully wrote to {path}")
    except OSError:
        path = filename
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Fallback: successfully wrote to {path}")

if __name__ == "__main__":
    main()
