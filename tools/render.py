#!/usr/bin/env python3
"""Render episodes/epNN.yaml into episodes/epNN/{script,subtitles,seedream-prompts}.md.

Usage: python3 tools/render.py ep03
The YAML is the source of truth; never edit the rendered files by hand.
"""
import sys, pathlib, yaml

STYLE_PREFIX = (
    "soft painted animation still, no outlines, gentle brushwork, warm muted palette, "
    "9:16 vertical, Emma (series design, match the EP. 02 storyboard frames)"
)

def main(ep):
    root = pathlib.Path(__file__).resolve().parent.parent
    data = yaml.safe_load((root / "episodes" / f"{ep}.yaml").read_text())["episode"]
    out = root / "episodes" / ep
    out.mkdir(exist_ok=True)
    n = data["number"]

    script, subs, prompts = [], [], []
    script += [f"# EP. {n:02d} · {data['title']}", "", data["feeling"], ""]
    subs += [f"# EP. {n:02d} subtitles · {data['title']}", "",
             "| shot | s | label | speaker | subtitle | inner voice (italic) |", "|---|---|---|---|---|---|"]
    prompts += [f"# EP. {n:02d} Seedream prompts · {data['title']}", "",
                f"Shared prefix: `{STYLE_PREFIX}`", ""]
    total = 4  # 3 s opening title + 1 s end card
    for sc in data["scenes"]:
        label = sc.get("month") or sc["id"]
        script += [f"## {label} · {sc['location']}", sc["summary"], ""]
        prompts += [f"## {label} · {sc['location']}", ""]
        first = True
        for sh in sc["shots"]:
            d = sh["duration_s"]; total += d
            script.append(f"**{sh['id']}** ({d}s)")
            script.append(f"Visual: {sh['visual']}")
            if sh.get("subtitle"):
                who = f" ({sh['speaker']})" if sh.get("speaker") else ""
                script.append(f"Subtitle{who}: {sh['subtitle']}")
            if sh.get("inner_voice"):
                script.append(f"*Inner voice: {sh['inner_voice']}*")
            script.append("")
            subs.append("| {} | {} | {} | {} | {} | {} |".format(
                sh["id"], d, (sc.get("month") or "") if first else "",
                sh.get("speaker") or "", sh.get("subtitle") or "",
                f"*{sh['inner_voice']}*" if sh.get("inner_voice") else ""))
            first = False
            prompts += [f"**{sh['id']}** ({d}s)", "", "```", f"{STYLE_PREFIX}. {sh['visual']}", "```", ""]
    dv = data["derived"]
    script += ["## Cover / YouTube / Description / Hashtags", "",
               "Cover title (line 1 slate Playfair, line 2 pink italic):", "```",
               dv["cover_title"]["line1"], dv["cover_title"]["line2"], "```", "",
               "YouTube title:", "```", dv["youtube_title"], "```", "",
               "Description:", "```", dv["description"], "```", "",
               "Hashtags:", "```", " ".join(dv["hashtags"]), "```", "",
               f"Runtime: {total}s including 3s opening title and 1s end card."]
    (out / "script.md").write_text("\n".join(script) + "\n")
    (out / "subtitles.md").write_text("\n".join(subs) + "\n")
    (out / "seedream-prompts.md").write_text("\n".join(prompts) + "\n")
    print(f"rendered {ep}: {sum(len(s['shots']) for s in data['scenes'])} shots, {total}s")

if __name__ == "__main__":
    main(sys.argv[1])
