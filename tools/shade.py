"""Optional offline ambient shading pass for the study views. Requires numpy and embreex."""

import gzip
import json
from pathlib import Path

import numpy as np
from embreex.mesh_construction import TriangleMesh
from embreex.rtcore_scene import EmbreeScene

folder = Path(__file__).resolve().parents[1] / "learning/static/learning/models"
data = json.loads((folder / "atlas.json").read_bytes())
rng = np.random.default_rng(527)
for key, ids in data["studies"].items():
    positions, normals, triangles = [], [], []
    offset = 0
    for i in ids:
        _, system, packet, start, nv, ni, _ = data["parts"][i]
        if packet != key:
            continue
        if not positions:
            buf = gzip.decompress((folder / f"{key}.bin.gz").read_bytes())
        positions.append(np.frombuffer(buf, "<f4", nv * 3, start).reshape(-1, 3))
        normals.append(
            np.frombuffer(buf, "<i2", nv * 3, start + nv * 12).reshape(-1, 3) / 32767.0
        )
        triangles.append(
            np.frombuffer(buf, "<u4", ni, start + ((nv * 18 + 3) // 4) * 4).reshape(
                -1, 3
            )
            + offset
        )
        offset += nv
    scene = EmbreeScene()
    points = np.concatenate(positions)
    normal = np.concatenate(normals).astype("f")
    geometry = TriangleMesh(scene, points, np.concatenate(triangles).astype("i"))
    reach = np.ptp(points, axis=0).max() * 0.14
    origins = points + normal * reach * 0.012
    total = np.zeros(len(points))
    for step in range(36):
        direction = rng.normal(size=(1, 3)).astype("f")
        direction /= np.linalg.norm(direction)
        ray = normal + direction
        ray /= np.maximum(np.linalg.norm(ray, axis=1, keepdims=True), 1e-6)
        hits = scene.run(
            origins, ray, dists=np.full(len(ray), reach, dtype="f"), query="OCCLUDED"
        )
        total += hits != -1
    print(key, total.mean(), total.max(), flush=True)
    (folder / f"{key}.ao").write_bytes(
        np.clip(255 - total * (227 / 36), 40, 255).astype("uint8").tobytes()
    )
