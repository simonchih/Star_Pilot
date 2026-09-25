"""Extract legacy RPA assets without executing pickle globals or overwriting edits."""
import hashlib
import io
import json
import pickle
from pathlib import Path
import zlib

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".tga", ".avif"}


class IndexReader(pickle.Unpickler):
    def find_class(self, module, name):
        raise ValueError("Archive index must contain only data")


def main():
    manifest = []
    for archive in GAME.rglob("*.rpa"):
        with archive.open("rb") as source:
            header = source.readline().split()
            if header[0] not in (b"RPA-2.0", b"RPA-3.0"):
                raise ValueError(f"Unsupported archive: {archive}")
            offset = int(header[1], 16)
            key = int(header[2], 16) if header[0] == b"RPA-3.0" else 0
            source.seek(offset)
            index = IndexReader(io.BytesIO(zlib.decompress(source.read())), encoding="latin1").load()
            for name, chunks in sorted(index.items()):
                name = name.decode("utf-8") if isinstance(name, bytes) else name
                relative = Path(name.replace("\\", "/"))
                if relative.is_absolute() or ".." in relative.parts:
                    raise ValueError(f"Unsafe archive path: {name}")
                is_image = relative.suffix.lower() in IMAGES
                destination = GAME / ("images" if is_image else "") / relative
                if is_image and relative.parts[0] == "images":
                    destination = GAME / relative
                if not destination.resolve().is_relative_to(GAME.resolve()):
                    raise ValueError(name)
                content = bytearray()
                for chunk in chunks:
                    start, size = chunk[0] ^ key, chunk[1] ^ key
                    prefix = chunk[2] if len(chunk) == 3 else b""
                    if isinstance(prefix, str):
                        prefix = prefix.encode("latin1")
                    source.seek(start)
                    data = source.read(size)
                    if len(data) != size:
                        raise ValueError(f"Truncated entry: {name}")
                    content.extend(prefix + data)
                if destination.exists() and destination.read_bytes() != content:
                    raise ValueError(f"Conflicting existing file: {destination}")
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(content)
                manifest.append(dict(archive=archive.name, original=name,
                                     destination=destination.relative_to(ROOT).as_posix(),
                                     bytes=len(content), image=is_image,
                                     sha256=hashlib.sha256(content).hexdigest()))
    (ROOT / "migration" / "assets.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Extracted {len(manifest)} entries, {sum(x['image'] for x in manifest)} images")


if __name__ == "__main__":
    main()
