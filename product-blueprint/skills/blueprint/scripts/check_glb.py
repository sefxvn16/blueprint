#!/usr/bin/env python3
"""Kiểm tra nhanh file .glb nhị phân (0 thư viện ngoài) cho hợp đồng asset 3D.

In đúng một dòng máy đọc được:
  RESULT {"ok": true/false, ...}
Thoát 0 nếu đạt mọi điều kiện, 1 nếu có lỗi hoặc vượt ngưỡng.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import struct
import sys
from pathlib import Path

JSON_CHUNK = 0x4E4F534A
TRIANGLES, TRIANGLE_STRIP, TRIANGLE_FAN = 4, 5, 6
SCALE_TOLERANCE = 1e-3
IDENTITY = [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0]
FORBIDDEN_BY_TARGET = {
    "godot": {"EXT_meshopt_compression", "KHR_draco_mesh_compression"},
    "web": set(),
    "any": set(),
}


def parse_glb(path: Path) -> dict:
    data = path.read_bytes()
    if len(data) < 20:
        raise ValueError("File quá nhỏ, không phải GLB hợp lệ.")
    magic, version, total_len = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or version != 2:
        raise ValueError(f"Header không hợp lệ: magic={magic!r}, version={version}")
    if total_len > len(data):
        raise ValueError("File bị cắt cụt (total_len > kích thước thực).")

    offset = 12
    while offset + 8 <= len(data):
        chunk_len, chunk_type = struct.unpack_from("<II", data, offset)
        offset += 8
        if chunk_type == JSON_CHUNK:
            return json.loads(data[offset : offset + chunk_len].decode("utf-8"))
        offset += chunk_len
    raise ValueError("Không tìm thấy JSON chunk trong GLB.")


def multiply(a: list[float], b: list[float]) -> list[float]:
    return [
        sum(a[k * 4 + row] * b[col * 4 + k] for k in range(4))
        for col in range(4)
        for row in range(4)
    ]


def local_matrix(node: dict) -> list[float]:
    if "matrix" in node:
        return [float(v) for v in node["matrix"]]
    tx, ty, tz = node.get("translation", [0.0, 0.0, 0.0])
    x, y, z, w = node.get("rotation", [0.0, 0.0, 0.0, 1.0])
    sx, sy, sz = node.get("scale", [1.0, 1.0, 1.0])
    return [
        (1 - 2 * (y * y + z * z)) * sx,
        (2 * (x * y + z * w)) * sx,
        (2 * (x * z - y * w)) * sx,
        0.0,
        (2 * (x * y - z * w)) * sy,
        (1 - 2 * (x * x + z * z)) * sy,
        (2 * (y * z + x * w)) * sy,
        0.0,
        (2 * (x * z + y * w)) * sz,
        (2 * (y * z - x * w)) * sz,
        (1 - 2 * (x * x + y * y)) * sz,
        0.0,
        tx,
        ty,
        tz,
        1.0,
    ]


def local_scale(node: dict) -> list[float]:
    if "matrix" in node:
        m = node["matrix"]
        return [math.sqrt(sum(float(m[col * 4 + row]) ** 2 for row in range(3))) for col in range(3)]
    return [float(v) for v in node.get("scale", [1.0, 1.0, 1.0])]


def transform_point(m: list[float], p: tuple[float, float, float]) -> list[float]:
    return [m[row] * p[0] + m[4 + row] * p[1] + m[8 + row] * p[2] + m[12 + row] for row in range(3)]


def world_matrices(gltf: dict) -> dict[int, list[float]]:
    nodes = gltf.get("nodes", [])
    children = {c for node in nodes for c in node.get("children", [])}
    roots = [i for i in range(len(nodes)) if i not in children]
    result: dict[int, list[float]] = {}
    stack = [(i, IDENTITY) for i in roots]
    while stack:
        index, parent = stack.pop()
        if index in result or not 0 <= index < len(nodes):
            continue
        result[index] = multiply(parent, local_matrix(nodes[index]))
        stack.extend((c, result[index]) for c in nodes[index].get("children", []))
    return result


def triangle_count(prim: dict, accessors: list[dict]) -> int:
    source = prim.get("indices", prim.get("attributes", {}).get("POSITION"))
    if source is None or not 0 <= source < len(accessors):
        return 0
    count = accessors[source].get("count", 0)
    mode = prim.get("mode", TRIANGLES)
    if mode == TRIANGLES:
        return count // 3
    if mode in (TRIANGLE_STRIP, TRIANGLE_FAN):
        return max(0, count - 2)
    return 0


def inspect_gltf(gltf: dict) -> dict:
    accessors = gltf.get("accessors", [])
    meshes = gltf.get("meshes", [])
    nodes = gltf.get("nodes", [])
    skins = gltf.get("skins", [])
    images = gltf.get("images", [])
    worlds = world_matrices(gltf)

    total_tris = sum(triangle_count(p, accessors) for mesh in meshes for p in mesh.get("primitives", []))

    mins = [math.inf] * 3
    maxs = [-math.inf] * 3
    for index, node in enumerate(nodes):
        mesh_index = node.get("mesh")
        if mesh_index is None or not 0 <= mesh_index < len(meshes):
            continue
        for prim in meshes[mesh_index].get("primitives", []):
            pos = prim.get("attributes", {}).get("POSITION")
            if pos is None or not 0 <= pos < len(accessors):
                continue
            acc = accessors[pos]
            if len(acc.get("min", [])) != 3 or len(acc.get("max", [])) != 3:
                continue
            for corner in itertools.product(*zip(acc["min"], acc["max"])):
                point = transform_point(worlds.get(index, IDENTITY), corner)
                for axis in range(3):
                    mins[axis] = min(mins[axis], point[axis])
                    maxs[axis] = max(maxs[axis], point[axis])
    has_bounds = mins[0] != math.inf

    joints = {j for skin in skins for j in skin.get("joints", [])}
    scaled_nodes = [
        node.get("name", f"node_{index}")
        for index, node in enumerate(nodes)
        if index not in joints and any(abs(s - 1.0) > SCALE_TOLERANCE for s in local_scale(node))
    ]

    return {
        "meshes": len(meshes),
        "tris": total_tris,
        "skins": len(skins),
        "bones": sum(len(s.get("joints", [])) for s in skins),
        "animations": [a.get("name", f"anim_{i}") for i, a in enumerate(gltf.get("animations", []))],
        "images": len(images),
        "external_images": [i["uri"] for i in images if "uri" in i and not i["uri"].startswith("data:")],
        "extensions_required": gltf.get("extensionsRequired", []),
        "extensions_used": gltf.get("extensionsUsed", []),
        "bbox_m": [round(maxs[a] - mins[a], 4) for a in range(3)] if has_bounds else None,
        "min_y": round(mins[1], 4) + 0.0 if has_bounds else None,
        "scaled_nodes": scaled_nodes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm tra file .glb theo hợp đồng 3D.")
    parser.add_argument("file", help="Đường dẫn tới file .glb")
    parser.add_argument("--target", choices=sorted(FORBIDDEN_BY_TARGET), default="any")
    parser.add_argument("--max-tris", type=int, default=0, help="Ngân sách tam giác tối đa (0 = bỏ qua)")
    parser.add_argument("--max-bones", type=int, default=0, help="Số xương tối đa (0 = bỏ qua)")
    parser.add_argument("--forbid-ext", default="", help="Danh sách extension cấm, cách nhau bằng dấu phẩy")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"RESULT {json.dumps({'ok': False, 'file': str(path), 'issues': ['Không tìm thấy file']}, ensure_ascii=False)}")
        return 1

    try:
        info = inspect_gltf(parse_glb(path))
    except Exception as exc:
        print(f"RESULT {json.dumps({'ok': False, 'file': str(path), 'issues': [str(exc)]}, ensure_ascii=False)}")
        return 1

    issues: list[str] = []
    forbidden = {e.strip() for e in args.forbid_ext.split(",") if e.strip()} | FORBIDDEN_BY_TARGET[args.target]
    for ext in info["extensions_required"]:
        if ext in forbidden:
            issues.append(f"Chứa extension bị cấm cho target={args.target}: {ext}")
    if args.max_tris > 0 and info["tris"] > args.max_tris:
        issues.append(f"Vượt ngân sách tam giác: {info['tris']} > {args.max_tris}")
    if args.max_bones > 0 and info["bones"] > args.max_bones:
        issues.append(f"Vượt số xương: {info['bones']} > {args.max_bones}")
    if info["external_images"]:
        issues.append(f"Có ảnh tham chiếu ngoài chưa nhúng: {info['external_images']}")
    if info["scaled_nodes"]:
        issues.append(f"Node chưa apply scale (scale khác 1): {info['scaled_nodes']}")

    result = {
        "ok": not issues,
        "file": str(path),
        "size_bytes": path.stat().st_size,
        **info,
        "issues": issues,
    }
    print(f"RESULT {json.dumps(result, ensure_ascii=False)}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
