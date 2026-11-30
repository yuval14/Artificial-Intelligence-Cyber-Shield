"""Read-only history and document metadata audit; aggregate counts only."""
import subprocess, re, json, io, zipfile, sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from security_hygiene import PATTERNS
def git(*args): return subprocess.check_output(["git",*args])
counts=Counter(); findings=Counter()
def scan(data, scope):
    for name, pattern in PATTERNS.items():
        if re.search(pattern,data): findings[scope+":"+name]+=1
def document(data, suffix):
    counts["documents_attempted"]+=1
    try:
        if suffix==".pdf":
            from pypdf import PdfReader
            r=PdfReader(io.BytesIO(data),strict=False)
            if r.is_encrypted: counts["documents_unreadable"]+=1; return
            m=r.metadata or {}
            scan(str(m).encode(),"metadata")
            if any(m.get(k) for k in ("/Author","/Creator","/Subject","/Keywords")): counts["metadata_review_candidates"]+=1
            if r.attachments: counts["embedded_attachment_candidates"]+=1
        else:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                names=z.namelist()
                for name in ("docProps/core.xml","docProps/custom.xml","docProps/app.xml"):
                    if name in names:
                        if z.getinfo(name).file_size>2_000_000: raise ValueError("metadata limit")
                        raw=z.read(name); scan(raw,"metadata")
                        root=ET.fromstring(raw)
                        if name=="docProps/core.xml" and any(e.text for e in root if e.tag.split("}")[-1] in ("creator","lastModifiedBy","subject","keywords","description")): counts["metadata_review_candidates"]+=1
                        if name=="docProps/custom.xml": counts["custom_property_candidates"]+=1
                if any(re.search(r"(^|/)(embeddings|externalLinks)/|vbaProject\.bin$",n,re.I) for n in names): counts["embedded_attachment_candidates"]+=1
        counts["documents_read"]+=1
    except Exception: counts["documents_unreadable"]+=1
def main():
    # All objects reachable from fetched refs; no reflogs or unreachable objects.
    ids={line.split(b" ",1)[0] for line in git("rev-list","--objects","--all").splitlines()}
    counts["reachable_objects"]=len(ids)
    batch=subprocess.check_output(["git","cat-file","--batch-check=%(objectname) %(objecttype) %(objectsize)"],input=b"\n".join(sorted(ids))+b"\n")
    for line in batch.splitlines():
        oid,kind,size=line.split()
        if kind!=b"blob": continue
        counts["history_blobs"]+=1
        if int(size)>10_000_000: counts["history_large_skipped"]+=1; continue
        data=git("cat-file","blob",oid.decode())
        if b"\0" in data[:8192]: counts["history_binary_skipped"]+=1; continue
        counts["history_text_scanned"]+=1; scan(data,"history")
    for raw in filter(None,git("ls-files","-z").split(b"\0")):
        p=Path(raw.decode("utf-8","surrogateescape"))
        suffix=p.suffix.lower()
        if suffix in {".pdf",".docx",".xlsx",".pptx",".docm",".xlsm",".pptm"}:
            if p.is_symlink() or not p.is_file() or p.stat().st_size>25_000_000: counts["documents_skipped"]+=1; continue
            document(p.read_bytes(),suffix)
        elif suffix in {".exe",".dll",".msi",".zip",".7z",".rar",".doc",".xls",".ppt"}: counts["other_binary_review_candidates"]+=1
    result={"schema":1,"commit":git("rev-parse","HEAD").decode().strip(),"counts":dict(counts),"finding_categories":dict(findings),"scope":"Reachable fetched Git text blobs; metadata of current supported Office/PDF documents only; not malware or comprehensive DLP scanning"}
    Path("security-audit-summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))
    return int(bool(findings) or bool(counts["documents_unreadable"]))
if __name__=="__main__": sys.exit(main())
