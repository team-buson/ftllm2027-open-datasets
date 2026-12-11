"""datasets.yaml の HF のデータセットについて、license・language・gated を HF の API から取り直して書き戻す。
使い方: python scripts/fetch_hf_meta.py   （要 pyyaml）"""
import datetime, json, pathlib, urllib.request, yaml

P = pathlib.Path(__file__).resolve().parent.parent / "datasets.yaml"
head = "".join(l for l in P.read_text().splitlines(True) if l.startswith("#"))
data = yaml.safe_load(P.read_text())
today = datetime.date.today().isoformat()
for d in data["datasets"]:
    if "id" not in d:
        continue
    try:
        with urllib.request.urlopen(f"https://huggingface.co/api/datasets/{d['id']}", timeout=20) as r:
            j = json.load(r)
        c = j.get("cardData") or {}
        d["license"] = c.get("license") or "記載なし"
        lang = c.get("language")
        d["language"] = ", ".join(lang) if isinstance(lang, list) else (lang or "記載なし")
        g = j.get("gated")
        d["gated"] = {False: "不要", "auto": "自動の承認", "manual": "手動の承認"}.get(g, str(g))
    except Exception as e:
        d["license"] = d["language"] = d["gated"] = f"取得できず（{type(e).__name__}）"
    d["meta_checked"] = today
P.write_text(head + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=200))
print("updated", P)
