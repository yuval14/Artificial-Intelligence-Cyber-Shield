"""Conservative current-tree secret checks; never print matched content."""
import re, subprocess, sys
from pathlib import Path
PATTERNS={
"private-key":rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----",
"github-token":rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,})\b",
"aws-access-key":rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
"google-api-key":rb"\bAIza[A-Za-z0-9_-]{35}\b",
"slack-token":rb"\bxox[baprs]-[A-Za-z0-9-]{20,}\b",
"openai-key":rb"\bsk-(?:proj-|svcacct-)[A-Za-z0-9_-]{35,}\b",
"credential-url":rb"https?://[^/\s:@]+:[^/\s@]+@",
}
def matches(data):
    return [name for name,pattern in PATTERNS.items() if re.search(pattern,data)]
def main():
    names=subprocess.check_output(["git","ls-files","-z"]).split(b"\0")
    failures=[]; skipped=[]; checked=0
    for raw in filter(None,names):
        p=Path(raw.decode("utf-8","surrogateescape"))
        if p.is_symlink() or not p.is_file():
            skipped.append(str(p)); continue
        if p.stat().st_size>10_000_000:
            skipped.append(str(p)); continue
        data=p.read_bytes()
        if b"\0" in data[:8192]:
            skipped.append(str(p)); continue
        checked+=1
        for kind in matches(data):
            failures.append((str(p),kind))
    for p,k in failures: print("REVIEW REQUIRED:",p,k)
    print(f"Checked {checked} tracked text files; skipped {len(skipped)} binary, large, symlink or missing files; {len(failures)} findings.")
    for p in skipped: print("NOT SCANNED:",p)
    return bool(failures)
if __name__=="__main__": sys.exit(main())
