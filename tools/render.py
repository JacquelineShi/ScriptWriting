#!/usr/bin/env python3
"""Render episodes/epNN.yaml into episodes/epNN/{script,subtitles,prompts}.md.

Usage: python3 tools/render.py ep03
The YAML is the source of truth; never edit the rendered files by hand.
"""
import sys, pathlib, yaml

STYLE_PREFIX = (
    "hand-painted gouache animation still, vintage editorial illustration meets European "
    "indie 2D animation, soft painted shapes without ink outlines, subtle paper texture, "
    "refined palette, cinematic light, 9:16 vertical, characters per approved designs"
)
END_CARD_S = 1


def g(d, *keys):
    """First present, non-empty value among keys (older files used other field names)."""
    for k in keys:
        if d.get(k):
            return d[k]
    return None


def main(ep):
    root = pathlib.Path(__file__).resolve().parent.parent
    data = yaml.safe_load((root / "episodes" / f"{ep}.yaml").read_text())["episode"]
    out = root / "episodes" / ep
    out.mkdir(exist_ok=True)
    n = data["number"]
    scenes = data.get("scenes") or []

    zh = data.get("zh") or {}
    title_zh = data.get("title_zh")
    script = [f"# EP. {n:02d} · {data['title']}" + (f" / {title_zh}" if title_zh else ""), ""]

    # 中文速览: read this first to judge whether the story works
    if zh:
        script += ["## 中文速览", ""]
        if zh.get("feeling"):
            script += [f"**感受：** {zh['feeling']}", ""]
        if zh.get("logline"):
            script += [f"**故事：** {zh['logline']}", ""]
        if zh.get("outline"):
            script += ["**脉络：**", "", zh["outline"].rstrip(), ""]
        beats = data.get("beats") or []
        if beats:
            where = {}
            for sc in scenes:
                for b in sc.get("beats") or []:
                    where.setdefault(b, []).append(sc["id"])
            script += ["**节拍 → 场次：**", "", "| 节拍 | 发生了什么变化 | 场次 |", "|---|---|---|"]
            for b in beats:
                script.append(f"| {b['id']} | {b.get('change_zh') or b.get('change')} | {', '.join(where.get(b['id'], [])) or '未落到场次'} |")
            script.append("")
        script += ["---", "", "## Script / 分镜（中英对照）", ""]
    if data.get("feeling"):
        script += [f"_{data['feeling']}_", ""]
    if data.get("thesis"):
        script += [f"Thesis (internal, never on screen): {data['thesis']}", ""]
    post = [f"# EP. {n:02d} post-production sheet · {data['title']}", "",
            "Everything here is added in post: dialogue subtitles (white Satoshi), inner voice "
            "(italic), phone messages, time labels, the Bondary interface.", "",
            "| shot | s | time label | dialogue | phone texts | inner voice |",
            "|---|---|---|---|---|---|"]
    prompts = [f"# EP. {n:02d} image and motion prompts · {data['title']}", "",
               f"Image prefix: `{STYLE_PREFIX}`", ""]

    total = END_CARD_S
    for sc in scenes:
        label = g(sc, "label", "month")
        head = " · ".join(x for x in [label, sc.get("location")] if x)
        script += [f"## {sc['id']} · {head}", sc.get("summary") or ""]
        if sc.get("summary_zh"):
            script.append(sc["summary_zh"])
        script.append("")
        prompts += [f"## {sc['id']} · {head}", ""]
        first = True
        for sh in sc.get("shots") or []:
            d = sh.get("duration_s") or 0
            total += d
            image, motion = g(sh, "image", "visual"), sh.get("motion")
            dialogue = g(sh, "dialogue", "subtitle")
            texts = sh.get("texts") or []
            script.append(f"**{sh['id']}** ({d}s)")
            if sh.get("zh"):
                script.append(f"画面：{sh['zh']}")
            if image:
                script.append(f"Picture: {image}")
            if motion:
                script.append(f"Motion: {motion}")
            for t in texts:
                line = f"Text from {t['from']}: \"{t['text']}\""
                if t.get("zh"):
                    line += f"（{t['zh']}）"
                script.append(line)
            if dialogue:
                who = sh.get("speaker") or "?"
                script.append(f"**{who.upper()}:** {dialogue}")
                if sh.get("dialogue_zh"):
                    script.append(f"　{who}：{sh['dialogue_zh']}")
            if sh.get("inner_voice"):
                script.append(f"*Emma (inner voice): {sh['inner_voice']}*")
            script.append("")
            post.append("| {} | {} | {} | {} | {} | {} |".format(
                sh["id"], d, (label or "") if first else "",
                f"{sh.get('speaker') or '?'}: {dialogue}" if dialogue else "",
                "<br>".join(f"{t['from']}: {t['text']}" for t in texts),
                f"*{sh['inner_voice']}*" if sh.get("inner_voice") else ""))
            first = False
            if image:
                prompts += [f"**{sh['id']}** ({d}s)", "", "Image:", "```", f"{STYLE_PREFIX}. {image}", "```"]
                if motion:
                    prompts += ["Motion:", "```", motion, "```"]
                prompts.append("")
        if sc.get("product"):
            script += [f"**The Read:** \"{data.get('the_read')}\"",
                       f"Reading: {data.get('reads_from')}",
                       "**Bondary:** Stop guessing. Start knowing.", ""]
            post.append(f"| {sc['id']} | | | | | The Read: {data.get('the_read')} / tagline |")

    script += [f"**End card** ({END_CARD_S}s): follow for more thoughts on love and dating", "",
               f"Runtime: {total}s including the end card.", ""]
    dv = data.get("derived") or {}
    ct = dv.get("cover_title") or {}
    script += ["## Cover / YouTube / Description / Hashtags", "",
               "Cover title (line 1 slate Playfair, line 2 pink italic):", "```",
               str(ct.get("line1")), str(ct.get("line2")), "```", "",
               "YouTube title:", "```", str(dv.get("youtube_title")), "```", "",
               "Description:", "```", str(dv.get("description")), "```", "",
               "Hashtags:", "```", " ".join(dv.get("hashtags") or []), "```"]

    (out / "script.md").write_text("\n".join(script) + "\n")
    (out / "subtitles.md").write_text("\n".join(post) + "\n")
    (out / "prompts.md").write_text("\n".join(prompts) + "\n")
    old = out / "seedream-prompts.md"
    if old.exists():
        old.unlink()
    shots = sum(len(s.get("shots") or []) for s in scenes)
    print(f"rendered {ep}: {shots} shots, {total}s")


if __name__ == "__main__":
    main(sys.argv[1])
