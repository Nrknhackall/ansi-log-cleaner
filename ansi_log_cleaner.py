"""Remove common ANSI terminal controls from local UTF-8 logs."""
from __future__ import annotations
import argparse
import os
from pathlib import Path
import re
import tempfile
import unicodedata

CSI=re.compile(r"(?:\x1b\[|\x9b)[0-?]*[ -/]*[@-~]")
OSC=re.compile(r"(?:\x1b\]|\x9d).*?(?:\x07|\x1b\\|\x9c)",re.DOTALL)

def clean(text:str)->str:
    text=OSC.sub("",text); text=CSI.sub("",text)
    return "".join(ch for ch in text if ch in "\n\r\t" or unicodedata.category(ch)!="Cc")

def clean_file(source:Path,destination:Path)->None:
    if source.resolve()==destination.resolve(): raise ValueError("source and destination must be different paths")
    try: text=source.read_text(encoding="utf-8-sig")
    except UnicodeError as exc: raise ValueError("input must be UTF-8 text") from exc
    result=clean(text); destination.parent.mkdir(parents=True,exist_ok=True)
    fd,temp=tempfile.mkstemp(prefix=destination.name+".",suffix=".tmp",dir=destination.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf-8",newline="\n") as stream: stream.write(result)
        os.replace(temp,destination)
    finally:
        if os.path.exists(temp): os.unlink(temp)

def main():
    parser=argparse.ArgumentParser(description="Remove ANSI CSI/OSC sequences and nonprinting controls from UTF-8 text.")
    parser.add_argument("source",type=Path); parser.add_argument("destination",type=Path); args=parser.parse_args()
    try: clean_file(args.source,args.destination)
    except (OSError,ValueError) as exc: print(f"error: {exc}"); return 2
    print(f"Wrote cleaned text: {args.destination}"); return 0

if __name__=="__main__": raise SystemExit(main())
