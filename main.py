def write_output():
    import os
    import sys

    LINE = "You mentioned switching to Starlink, and my signal bars dropped in pure, professional jealousy; I am not taking questions."
    content = LINE + "\n"

    if len(content) < 1 or len(content) > 200:
        raise ValueError(f"Content length {len(content)} is outside 1-200 range.")
    if content.strip() == "":
        raise ValueError("Content must not be entirely whitespace.")
    if content.endswith("\n") and len(content) > 1 and content[:-1].count("\n") != 0:
        raise ValueError("Content must be exactly one line.")
        
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        try: os.makedirs(out_dir)
        except Exception: pass
        
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(content)
    except Exception as e:
        print(f"Error writing to {out_path} (likely exceeded 200-char gate): {e}", file=sys.stderr)
        sys.exit(1)
        
    if out_dir != "/output":
        try:
            if not os.path.isdir("/output"): os.makedirs("/output")
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception: pass
        
    print(f"{out_path} ({len(content)})")
    
if __name__ == "__main__":
    write_output()
