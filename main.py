import os
import sys

LINE = "Took a 'shortcut' through IKEA -- followed arrows, bought a lamp, missed two exits."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Invalid content length or content is only whitespace")
    
    output_path = output_dir + os.sep + "entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    
    print(f"{output_path} {len(content)}")

if __name__ == "__main__":
    main()
