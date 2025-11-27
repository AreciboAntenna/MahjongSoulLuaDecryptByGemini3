import sys
from pathlib import Path

from poc import decrypt_soul_lua

if __name__ == "__main__":
    wd = Path(sys.argv[1])
    out = wd / "aes_decrypted"
    out.mkdir(exist_ok=True)
    print("work dir:", wd)
    for i in wd.iterdir():
        if i.name.endswith(".lua"):
            with i.open("r", encoding="utf-8") as f:
                res = decrypt_soul_lua(f.read())
            with (out / i.name).open("w", encoding="utf-8") as f:
                f.write(res)
            print(i)
    

