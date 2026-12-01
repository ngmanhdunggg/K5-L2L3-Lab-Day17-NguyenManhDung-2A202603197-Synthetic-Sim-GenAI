"""Validate Day 17 deliverables. Structural checks do not score visual quality."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml  # noqa: E402
from simkit.labels import ROAD  # noqa: E402


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate():
    review = (ROOT / "report/carla_review.md").read_text(encoding="utf-8")
    sections = re.findall(r"^## (\d+)\. (\S+\.png)\n(.*?)(?=^## |\Z)",
                          review, re.M | re.S)
    require(len(sections) == 30, "CARLA report must have 30 image sections")
    require(len({name for _, name, _ in sections}) == 30, "Duplicate CARLA image")
    for index, (number, name, body) in enumerate(sections, 1):
        require(int(number) == index, "CARLA sections are out of order")
        for field in ("Hiện trạng", "Nhận xét nhãn", "Cần cải thiện kịch bản"):
            require(re.search(rf"^- {field}:\s*\S[^\n]*", body, re.M),
                    f"Missing CARLA field: {name}: {field}")
        for folder in ("data/class_pack/road/qc/rgb", "labels_carla/overlay"):
            require((ROOT / folder / name).is_file(), f"Missing CARLA asset: {name}")
    require("## Tổng kết cả lô" in review, "Missing batch conclusion")

    images = {}
    hashes = set()
    groups = Counter()
    for path in sorted((ROOT / "ai_images").iterdir()):
        if path.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp"}:
            continue
        match = re.fullmatch(r"(g[1-5])_\d{2}\.(png|jpg|jpeg|webp)", path.name)
        require(match is not None, f"Unexpected AI image name: {path.name}")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        require(digest not in hashes, f"Duplicate AI image bytes: {path.name}")
        hashes.add(digest)
        groups[match[1]] += 1
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            images[path.name] = image.size
    require(20 <= len(images) <= 30, "Need 20-30 AI images")
    require(all(groups[f"g{i}"] >= 4 for i in range(1, 6)), "Each group needs 4 images")
    labels = parse_xml(ROOT / "ai_images/boxes.xml", "Day17-ai-images", images, ROAD)
    counts = Counter()
    duplicate_candidates = []
    for name, boxes in labels.items():
        require(bool(boxes), f"Image has no boxes: {name}")
        seen = set()
        for box in boxes:
            x, y, r, b = box["bounds"]
            require(min(r-x, b-y) >= 20, f"Box below size threshold: {name}")
            key = (box["label"], tuple(box["bounds"]))
            require(key not in seen, f"Duplicate box: {name}")
            seen.add(key)
            counts[box["label"]] += 1
        for i, a in enumerate(boxes):
            for j, b in enumerate(boxes[i+1:], i+1):
                if a["label"] != b["label"]:
                    continue
                x1, y1, x2, y2 = a["bounds"]
                u1, v1, u2, v2 = b["bounds"]
                inter = max(0, min(x2, u2)-max(x1, u1))*max(0, min(y2, v2)-max(y1, v1))
                union = (x2-x1)*(y2-y1)+(u2-u1)*(v2-v1)-inter
                if inter/union > 0.8:
                    duplicate_candidates.append({"image": name, "boxes": [i, j]})
    require(not duplicate_candidates, f"Review overlapping duplicate candidates: {duplicate_candidates}")
    prompts = json.loads((ROOT / "report/generation_prompts.json").read_text(encoding="utf-8"))["images"]
    require(len(prompts) == len(images) and {p["name"] for p in prompts} == images.keys(),
            "Prompt manifest must cover each image exactly once")
    require(all(p["prompt"].strip() for p in prompts), "Empty generation prompt")
    audit = json.loads((ROOT / "report/ai_label_review.json").read_text(encoding="utf-8"))
    require(audit["total_images"] == len(images) and audit["total_boxes"] == sum(counts.values())
            and audit["classes"] == counts, "Label review totals differ from XML")
    for row in audit["images"]:
        require(row["final_boxes"] == len(labels[row["image"]]), "Per-image audit mismatch")
    for report in (ROOT / "report/carla_review.md", ROOT / "report/ai_images.md"):
        body = report.read_text(encoding="utf-8")
        require("\ufffd" not in body, f"Corrupt text encoding: {report.name}")
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", body):
            if "://" not in target and not target.startswith("#"):
                require((report.parent / target.split("#")[0]).exists(),
                        f"Broken report link: {report.name}: {target}")
    summary = {"status": "PASS", "scope": "local structure, image integrity, XML and report references; not instructor grading or autonomous-driving safety validation",
               "carla_reviews": len(sections), "ai_images": len(images), "groups": dict(groups),
               "boxes": sum(counts.values()), "classes": dict(counts),
               "occluded_boxes": sum(b["occluded"] == "1" for rows in labels.values() for b in rows),
               "python": sys.version.split()[0]}
    (ROOT / "report/validation.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    validate()
