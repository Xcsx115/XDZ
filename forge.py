#!/usr/bin/env python3
"""Mini Game Forge: one sentence -> playable mini game, packaged for Web/Douyin/TapTap."""
import argparse, json, shutil, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).parent
TEMPLATES = {
    "squishy": (["捏", "解压", "squishy"], "捏爆它！解压捏捏乐"),
    "slice": (["切", "水果", "slice"], "切爆它！水果大作战"),
    "reaction": (["反应", "测试", "reaction"], "反应力大挑战"),
}

def pick_template(prompt: str) -> str:
    for name, (keys, _) in TEMPLATES.items():
        if any(k in prompt for k in keys):
            return name
    return "squishy"

def build(prompt: str, title: str | None, out: Path) -> dict:
    name = pick_template(prompt)
    title = title or TEMPLATES[name][1]
    html = (ROOT / "templates" / f"{name}.html").read_text(encoding="utf-8").replace("__TITLE__", title)
    web = out / "web"
    web.mkdir(parents=True, exist_ok=True)
    (web / "index.html").write_text(html, encoding="utf-8")
    (web / "project.config.json").write_text(json.dumps(
        {"appid": "", "projectname": title, "compileType": "game"}, ensure_ascii=False, indent=2), encoding="utf-8")
    for pkg in ("douyin", "taptap"):
        with zipfile.ZipFile(out / f"{pkg}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(web / "index.html", "index.html")
            if pkg == "douyin":
                z.write(web / "project.config.json", "project.config.json")
    (out / "publish.md").write_text(
        f"# {title}\n\n一句话生成的解压小游戏，点开就能玩，你能坚持多久？\n\n"
        f"#小游戏 #解压 #抖音小站 #TapTap\n\n封面文案：{title}，不服来战\n", encoding="utf-8")
    return {"template": name, "title": title, "out": str(out)}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="一句话生成小游戏并打包")
    p.add_argument("prompt", help="例如：做个捏水果解压游戏")
    p.add_argument("--title", default=None)
    p.add_argument("--out", default="dist")
    a = p.parse_args()
    print(json.dumps(build(a.prompt, a.title, Path(a.out)), ensure_ascii=False, indent=2))
