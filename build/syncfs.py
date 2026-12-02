"""Write only what changed (C978 v2.2 QA run 3, 3 Dec 2026).

The course lives in an iCloud-synced folder. A build that deletes and recopies a folder (rmtree + copytree), or
rewrites a file with identical content, makes iCloud see a "conflict" and leave copies such as 'index 3.html' or
'purchase-orders 2/' next to the originals; those copies were then published. Every generated file goes through
these helpers: an unchanged file is not touched, a folder is synced file by file, and only files that are no longer
produced are removed.
"""
import os
import re
import shutil

_PDF_VOLATILE = re.compile(rb"/(CreationDate|ModDate) \(D:[^)]*\)|/ID \[<[0-9A-Fa-f]+> ?<[0-9A-Fa-f]+>\]|"
                           rb"<xmp:(CreateDate|ModifyDate|MetadataDate)>[^<]*</xmp:\w+>|<xmpMM:\w*ID>[^<]*</xmpMM:\w*ID>")


# iCloud conflict copies ('index 3.html', 'purchase-orders 2'): never deleted here; check_n8n_labs.py --fix-dupes
# moves the identical ones to the Trash and fails on the rest.
CONFLICT = re.compile(r"^(.+) [0-9]+((\.[A-Za-z0-9]+)?)$")


def _same(path, data, pdf=False):
    if not os.path.isfile(path):
        return False
    old = open(path, "rb").read()
    if pdf:
        return _PDF_VOLATILE.sub(b"", old) == _PDF_VOLATILE.sub(b"", data)
    return old == data


def write_if_changed(path, data, pdf=None):
    """Write text or bytes to path only if the content differs. PDFs compare without their timestamps and IDs.
    Returns True when the file was written."""
    if isinstance(data, str):
        data = data.encode("utf-8")
    pdf = path.lower().endswith(".pdf") if pdf is None else pdf
    if _same(path, data, pdf):
        return False
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp-build"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, path)
    return True


def copy_if_changed(src, dst):
    """Copy a file; dst may be a folder. Returns True when it was written."""
    if os.path.isdir(dst):
        dst = os.path.join(dst, os.path.basename(src))
    return write_if_changed(dst, open(src, "rb").read())


def sync_tree(src, dst, keep=()):
    """Make folder dst hold exactly the files of src (recursively), touching only files that differ.
    Names in keep (top level of dst) are left alone. Returns (written, removed)."""
    written = removed = 0
    want = set()
    for dp, _, fns in os.walk(src):
        for f in fns:
            rel = os.path.relpath(os.path.join(dp, f), src)
            want.add(rel)
            written += copy_if_changed(os.path.join(dp, f), os.path.join(dst, rel))
    if os.path.isdir(dst):
        for dp, dns, fns in os.walk(dst, topdown=False):
            for f in fns:
                rel = os.path.relpath(os.path.join(dp, f), dst)
                if rel not in want and rel.split(os.sep)[0] not in keep and not CONFLICT.match(f):
                    os.remove(os.path.join(dp, f)); removed += 1
            for d in dns:
                p = os.path.join(dp, d)
                if os.path.isdir(p) and not os.listdir(p) and os.path.relpath(p, dst).split(os.sep)[0] not in keep \
                        and not CONFLICT.match(d):
                    os.rmdir(p)
    return written, removed


def prune(folder, keep):
    """Remove the entries of folder (top level) whose names are not in keep."""
    if not os.path.isdir(folder):
        return 0
    n = 0
    for x in os.listdir(folder):
        if x not in keep and not CONFLICT.match(x):
            p = os.path.join(folder, x)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
            n += 1
    return n
