import sys
import os
import shutil
from pathlib import Path

if __name__ == "__main__":
    inpath = Path(sys.argv[1])
    outpath = Path(sys.argv[2])
    outpath.mkdir(exist_ok=True)
    for i in inpath.iterdir():
        if i.name.endswith("_chs.lua") or \
        i.name.endswith("_chs_t.lua") or \
        i.name.endswith("_en.lua") or \
        i.name.endswith("_jp.lua") or \
        i.name.endswith("_kr.lua"):
            os.replace(str(i.absolute()), str(outpath / i.name))
            print(i)
    

