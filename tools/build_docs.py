"""Build the asset index and one Markdown manual per instrument."""

import argparse
import hashlib
import json
import struct
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def display(value):
    if isinstance(value, list):
        return "、".join(map(display, value))
    if isinstance(value, dict):
        return "，".join(f"{name} = {display(item)}" for name, item in value.items())
    return {True: "是", False: "否"}.get(value, str(value)) if isinstance(value, bool) else str(value)


def field_range(field):
    unit = field.get("unit", "")
    if "options" in field:
        return "、".join(str(option[-1]) if isinstance(option, list) else str(option) for option in field["options"])
    if "min" not in field:
        return "由该步骤决定"
    step = f"，步长 {field['step']}{unit}" if "step" in field else ""
    return f"{field['min']}–{field['max']} {unit}".strip() + step


def inspect_glb(path):
    data = (ROOT / path).read_bytes()
    magic, version, length, json_length, chunk = struct.unpack_from("<4sIII4s", data)
    if (magic, version, length, chunk) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError(f"Invalid GLB header: {path}")
    gltf = json.loads(data[20:20 + json_length])
    for item in gltf.get("buffers", []) + gltf.get("images", []):
        if "uri" in item and not item["uri"].startswith("data:"):
            raise ValueError(f"GLB depends on an external resource: {path}")
    if not gltf.get("meshes"):
        raise ValueError(f"GLB has no meshes: {path}")
    return len(data), hashlib.sha256(data).hexdigest(), {
        node["name"] for node in gltf["nodes"] if "name" in node
    }


def bindings(asset_id, assigned, courses):
    rows = []
    for course_id in assigned:
        course = courses[course_id]
        fields = {field["key"]: field for field in course["fields"]}
        for unit in course["units"]:
            assets = unit["asset"]
            if asset_id not in (assets if isinstance(assets, list) else [assets]):
                continue
            for item in unit["fields"]:
                if item.get("asset", asset_id) != asset_id:
                    continue
                key = item["key"]
                field = fields.get(key, {})
                anchors = item.get("anchor") or "由工作台布置绑定"
                rows.append((
                    course["title"], f"`{key}` {field.get('label', '')}",
                    display(anchors), field_range(field),
                ))
        for port in course["ports"]:
            if port["asset"] == asset_id:
                rows.append((course["title"], f"`{port['id']}` {port['label']}",
                             port["anchor"], "电气连接"))
    return list(dict.fromkeys(rows))


def table(headers, rows):
    def line(cells):
        return "| " + " | ".join(str(cell).replace("|", "\\|") for cell in cells) + " |"

    return [line(headers), line(["---"] * len(headers)), *(line(row) for row in rows)]


def render(asset_id, asset, entry, note, check, sources, courses, nodes):
    prototype = asset["prototype"]
    authoring_file = "web-instruments.blend" if asset["authoring"] == "web" else "physics-lab.blend"
    lines = [
        f"# {asset['semanticLabel']}",
        "",
        f"资产 ID 为 `{asset_id}`。商用参考原型为 **{prototype['maker']} {prototype['model']}**。",
        "",
        f"[器材索引](../README.md) · [接入规范](../integration.md) · "
        f"[单件 GLB](../../{entry['glb']}) · [单件 OpenUSD](../../{entry['usd']}) · "
        f"[Blender 可编辑总库](../../{authoring_file})",
        "",
        "## 使用与验收",
        "",
        f"1. {note}",
        f"2. {check}",
        "3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。",
        "",
        "## 课程位置",
        "",
        *[f"- [{courses[key]['title']}](../courses.md#{key})" for key in entry["courses"]],
        "",
        "## 机械、光学与电气接口",
        "",
    ]
    interfaces = [
        (f"`{name}`", kind, "存在" if name in nodes else "查看课程映射或 GLB 节点列表")
        for kind, names in (("对准或接入点", asset["mounts"]), ("可动控制件", asset["controls"]))
        for name in names
    ]
    if interfaces:
        lines += table(("语义接口", "用途", "GLB 同名节点"), interfaces)
    else:
        lines.append("在场景中将整件模型作为被动部件布置，使用时参考课程的器材位置与连接关系。")
    rows = bindings(asset_id, entry["courses"], courses)
    lines += ["", "## 课程绑定", ""]
    if rows:
        lines += table(("课程", "运行时字段", "目标或挂点", "课程内范围"), rows)
    else:
        lines.append("在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。")
    lines += [
        "", "## 原型规格与建模范围", "",
        *table(("清单规格键", "记录值"), ((f"`{key}`", display(value))
               for key, value in prototype["specs"].items())),
        "", "已经实现的内容", "",
        *[f"- {value}" for value in prototype["implemented"]],
        "", "待补齐或实物校核的内容", "",
        *[f"- {value}" for value in prototype["missing"]],
    ]
    mass = asset["calibration"]["massKg"]
    lines += [
        "", f"实物校准状态为{'已校准' if asset['calibration']['realUnitTested'] else '待校准'}。"
        + (f"质量记录为 {mass} kg。" if mass is not None else "质量尚无校核值。"),
        "", "## 参考资料", "",
        *[f"- [{sources[key]['title']}]({sources[key]['url']})" for key in prototype["sources"]],
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify that generated files match the catalog")
    args = parser.parse_args()
    catalog = read_json("asset-catalog.json")
    courses = read_json("docs/courses.json")
    manifest = read_json("manifest.json")
    notes = dict()
    for line in (ROOT / "docs/operation-notes.tsv").read_text(encoding="utf-8").splitlines():
        key, instruction, expected = line.split("\t")
        if key in notes:
            raise ValueError(f"Duplicate notes: {key}")
        notes[key] = (instruction, expected)
    assets = catalog["assets"]
    if len(assets) != 99 or set(notes) != set(assets):
        raise ValueError("Expected 99 matching catalog and operation records")
    if len(courses) != 20 or set(courses) != set(catalog["assignments"]):
        raise ValueError("Expected 20 matching courses")

    outputs = {}
    index = {}
    for asset_id, asset in assets.items():
        usd = asset["usd"]
        stem = Path(usd).stem
        glb = f"web-glb/{stem}.glb" if asset["authoring"] == "web" else manifest["assets"][asset_id]["file"]
        size, digest, nodes = inspect_glb(glb)
        with (ROOT / usd).open("rb") as file:
            if file.read(8) != b"PXR-USDC":
                raise ValueError(f"Expected a binary OpenUSD asset: {usd}")
        manual = f"docs/assets/{stem}.md"
        assigned = [key for key, ids in catalog["assignments"].items() if asset_id in ids]
        if not assigned or manual in outputs or not asset["prototype"]["sources"]:
            raise ValueError(f"Invalid manual entry: {asset_id}")
        entry = {"label": asset["semanticLabel"], "glb": glb, "usd": usd, "manual": manual,
                 "courses": assigned, "glbBytes": size, "glbSha256": digest}
        index[asset_id] = entry
        outputs[manual] = render(asset_id, asset, entry, *notes[asset_id], catalog["sources"], courses, nodes)

    outputs["asset-index.json"] = json_text({"schemaVersion": 1, "assets": index})
    outputs["docs/README.md"] = "\n".join([
        "# 99 件器材的说明与使用规范", "",
        "[课程清单](courses.md) · [接入规范](integration.md) · [JSON 索引](../asset-index.json)", "",
        *table(("器材", "资产 ID", "商用参考原型"), (
            (f"[{entry['label']}]({entry['manual'].removeprefix('docs/')})", f"`{asset_id}`",
             f"{assets[asset_id]['prototype']['maker']} {assets[asset_id]['prototype']['model']}")
            for asset_id, entry in index.items()
        )),
        "",
    ])
    course_lines = ["# 20 个本科实验工作台", "", "[器材索引](README.md) · [课程 JSON](courses.json)", ""]
    for course_id, course in courses.items():
        course_lines += [f'<a id="{course_id}"></a>', f"## {course['title']}", "", course["description"], "",
                         f"课程 ID 为 `{course_id}`。", "", "器材", ""]
        course_lines += [
            f"- [{index[key]['label']}]({index[key]['manual'].removeprefix('docs/')})"
            for key in catalog["assignments"][course_id]
        ]
        course_lines += ["", "操作顺序", ""]
        course_lines += [
            f"{i}. **{step['label']}**。{step['task']} 提醒。{step['tip']}"
            for i, step in enumerate(course["steps"], 1)
        ]
        if course["configurations"]:
            course_lines += ["", "工况", "", *[
                f"- **{option['label']}**{('。' + option['notice']) if option['notice'] else ''}"
                for option in course["configurations"]
            ]]
        course_lines.append("")
    outputs["docs/courses.md"] = "\n".join(course_lines)
    if len({entry["glb"] for entry in index.values()}) != 99 or len({entry["usd"] for entry in index.values()}) != 99:
        raise ValueError("Each asset must have a unique GLB and USD")
    for path, content in outputs.items():
        target = ROOT / path
        if args.check:
            if target.read_text(encoding="utf-8") != content:
                raise ValueError(f"Stale generated documentation: {path}")
        else:
            target.write_text(content, encoding="utf-8", newline="\n")
    if len(list((ROOT / "docs/assets").glob("*.md"))) != 99:
        raise ValueError("Expected exactly 99 manual files")
    print("Verified 99 GLB files, 99 USDC files, 99 manuals and 20 course assignments.")


if __name__ == "__main__":
    main()
