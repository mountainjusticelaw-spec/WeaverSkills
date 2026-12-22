"""Compute the Dropbox content_hash of local files (4 MiB blocks; SHA-256 of concatenated block SHA-256 digests)."""
import hashlib, sys
def dbx_hash(path):
    blocks = []
    with open(path, "rb") as fh:
        while True:
            b = fh.read(4 * 1024 * 1024)
            if not b:
                break
            blocks.append(hashlib.sha256(b).digest())
    return hashlib.sha256(b"".join(blocks)).hexdigest()
if __name__ == "__main__":
    for p in sys.argv[1:]:
        import os
        print(dbx_hash(p), os.path.getsize(p), os.path.basename(p))
