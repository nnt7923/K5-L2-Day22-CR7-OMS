"""Gộp nhiều file CVAT for images 1.1 (mỗi thành viên export từ CVAT local) thành một file.

Cách dùng:
    python src/merge_cvat.py --out exports/before/oms.xml --expect 20 \
        exports/individual/before/Phu_oms.xml exports/individual/before/Phuc_oms.xml \
        exports/individual/before/Long_oms.xml

- Giữ nguyên box, skeleton, thuộc tính và tọa độ của từng <image>.
- Sắp xếp ảnh theo tên, đánh lại id từ 0.
- Dừng với lỗi nếu một ảnh xuất hiện ở hai file, hoặc số ảnh khác --expect.
- Không chép khối <meta>; chạy `python -m oms_lab strip-metadata` vẫn an toàn.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from defusedxml import ElementTree as SafeET
from xml.etree import ElementTree as ET


def merge(paths: list[Path], expect: int | None = None) -> ET.Element:
    images: dict[str, tuple[ET.Element, Path]] = {}
    for path in paths:
        root = SafeET.parse(path).getroot()
        for image in root.findall("image"):
            name = image.get("name")
            if not name:
                raise ValueError(f"{path}: <image> thiếu thuộc tính name")
            if name in images:
                raise ValueError(f"{name} có trong cả {images[name][1]} và {path}")
            images[name] = (image, path)
    if expect is not None and len(images) != expect:
        raise ValueError(f"có {len(images)} ảnh, cần {expect}: {sorted(images)}")
    out = ET.Element("annotations")
    ET.SubElement(out, "version").text = "1.1"
    for index, name in enumerate(sorted(images)):
        image = images[name][0]
        image.set("id", str(index))
        out.append(image)
    ET.indent(out, space="  ")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--expect", type=int, help="số ảnh bắt buộc trong file gộp")
    args = parser.parse_args(argv)
    try:
        root = merge(args.inputs, args.expect)
    except (ValueError, ET.ParseError) as exc:
        print(f"merge failed: {exc}", file=sys.stderr)
        return 2
    args.out.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(args.out, encoding="utf-8", xml_declaration=True)
    names = [image.get("name") for image in root.findall("image")]
    print(f"merged {len(names)} images -> {args.out}: {', '.join(n[4:8] for n in names)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
