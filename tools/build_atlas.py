"""Repack the pinned BodyParts3D geometry by study topic, then by system."""

import gzip
import json
import struct
from pathlib import Path
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parents[1]
REVISION = "1c38bf35c254a891200d3cedecfd57abebe83d8d"
BASE = f"https://raw.githubusercontent.com/ashemag/human-atlas/{REVISION}/public"
CACHE = ROOT / "tmp/source"
OUT = ROOT / "learning/static/learning/models"


def fetch(file):
    local = CACHE / Path(file).name
    if not local.exists():
        urlretrieve(f"{BASE}/{file}", local)
    return local


def dump(obj):
    return json.dumps(obj, separators=(",", ":")).encode()


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    source = json.loads(fetch("models/atlas.json").read_bytes())
    (OUT / "ATTRIBUTION.md").write_bytes(fetch("ATTRIBUTION.md").read_bytes())
    chunks = []
    for row in source["chunks"]:
        data = gzip.decompress(fetch(row["gzip"].lstrip("/")).read_bytes())
        assert len(data) == row["bytes"]
        chunks.append(data)
    parts = {p["id"]: p for p in source["parts"]}
    concepts = {c["id"]: c for c in source["concepts"]}
    # The upstream system heuristic confuses the cerebral and cardiac ventricles.
    for p in parts.values():
        if p["system"] == "cardiac" and p["bounds"][0][1] > 1.5:
            p["system"] = "nervous"
        if p["name"].endswith("tibialis posterior"):
            p["system"] = "muscular"

    def group(*ids):
        return list(
            dict.fromkeys(i for n in ids for i in concepts[f"FMA{n}"]["elements"])
        )

    def named(*ids):
        return [f"FJ{n}" for n in ids]

    def only(system, *ids):
        return [i for i in group(*ids) if parts[i]["system"] == system]

    studies = {
        "heart": group(7088)
        + named(2428, 3411, 3413, 2966, 3645, 2924, 3019, 2933, 3020, 3040, 2955),
        "brain": group(50801),
        "skull": [
            i for i in only("skeletal", 46565) if parts[i]["name"] != "Hyoid bone"
        ]
        + group(52748)
        + named(*range(1252, 1282)),
        "lungs": [i for i in group(7309, 7310, 7394) if i not in ("FJ2041", "FJ2044")]
        + named(2450, 2539),
        "kidneys": group(7203),
        "stomach": group(7148),
        "ribs": group(7574, 7485)
        + [i for i, p in parts.items() if "costal cartilage" in p["name"]],
        "eye": group(12515),
        "spine": group(13478),
        "pelvis": named(3152, 3288, 3393),
        "hand": only("skeletal", 9714),
        "pancreas": group(7198),
        "spleen": group(7196),
        "femur": group(24475),
        "aorta": group(3734),
        "liver": group(7197),
    }
    studies = {k: list(dict.fromkeys(v)) for k, v in studies.items()}
    systems = sorted({p["system"] for p in parts.values()})
    index = {}
    for key, ids in [
        *studies.items(),
        *((s, [i for i, p in parts.items() if p["system"] == s]) for s in systems),
    ]:
        data = bytearray()
        for i in ids:
            if i in index:
                continue
            p = parts[i]
            src = chunks[p["chunk"]]
            nv, ni = p["vertexCount"], p["indexCount"]
            index[i] = [p["name"], p["system"], key, len(data), nv, ni, p["conceptId"]]
            for field, size in [
                ("positions", nv * 12),
                ("normals", nv * 6),
                ("indices", ni * 4),
            ]:
                start = p[field]
                block = src[start : start + size]
                assert len(block) == size
                if field == "indices":
                    assert max(struct.unpack(f"<{ni}I", block)) < nv
                data.extend(block)
                data.extend(bytes(-len(data) % 4))
        if data:
            (OUT / f"{key}.bin.gz").write_bytes(
                gzip.compress(data, compresslevel=6, mtime=0)
            )
    assert len(index) == len(parts) == 2234
    assert all(set(c["elements"]) <= index.keys() for c in concepts.values())
    (OUT / "atlas.json").write_bytes(
        dump({"parts": index, "studies": studies, "concepts": concepts})
    )
    print(
        len(index),
        "meshes,",
        len(concepts),
        "concepts",
        {k: len(v) for k, v in studies.items()},
    )


if __name__ == "__main__":
    main()
