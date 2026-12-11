"""datasets.yaml と LICENSES.md の表から README.md を作る。使い方: python scripts/build_readme.py"""
import pathlib, yaml

R = pathlib.Path(__file__).resolve().parent.parent
data = yaml.safe_load((R / "datasets.yaml").read_text())["datasets"]

def link(d):
    if "id" in d:
        return f"[{d['id']}](https://huggingface.co/datasets/{d['id']})"
    return f"[{d['name']}]({d['url']})"

def row(d):
    f = lambda k: str(d.get(k, "")).replace("|", "／") or "未確認"
    return f"| {link(d)} | {f('format')} | {f('size')} | {f('language')} | {f('license')} | {f('gated')} | {f('notes')} | {f('meta_checked')} |"

hdr = "| データセット | 形式 | 件数 | 言語 | ライセンス | 利用申請 | 注意 | ライセンス等の取得日 |\n|---|---|---|---|---|---|---|---|"
cand = "\n".join(row(d) for d in data if d["status"] == "candidate")
excl = "\n".join(row(d) for d in data if d["status"] == "exclude")
(R / "README.md").write_text(f"""# ftllm2027-open-datasets

日本語の指示で動くコーディングエージェント（LLM-jp の FT-LLM 2027 の課題）を追加学習するのに使えそうな、公開のトラジェクトリ（エージェントが課題を解いた操作の記録）のデータセットの一覧。

> この README は `datasets.yaml` から `scripts/build_readme.py` で生成している。追加・修正は `datasets.yaml` へ（手順は [CONTRIBUTING.md](CONTRIBUTING.md)）。
> ライセンス・言語・利用申請は Hugging Face の API（cardData）から機械的に取った値で、各データセットの規約の原文を確認したものではない。使う前に必ず原文を読むこと。ライセンスごとの条件の要約は [LICENSES.md](LICENSES.md)。
> 件数は論文かデータセットのカードの記述で、中身はまだ数えていない。

⚠️ 評価に使う ja-terminal-bench-2-1（Terminal-Bench 2.1 の日本語版）の課題を含むデータは学習に入れない。

## 「形式」の列の意味

| 形式 | 中身 |
|---|---|
| terminal | 端末でコマンドを打って課題を解く記録（Terminal-Bench と同じ形。評価の課題にいちばん近い） |
| swe | software engineering の略。実在の GitHub リポジトリの不具合の報告（issue）を受けて、コードを直してテストに合格させる記録（SWE-bench と同じ形） |
| chat | 人がコーディングエージェントと対話したセッションの記録 |

## 候補

{hdr}
{cand}

## 学習に入れないもの

{hdr}
{excl}

## 使う前の確認

1. ライセンスの原文と利用申請（[LICENSES.md](LICENSES.md)）
2. 評価の課題と同じ課題名・リポジトリが入っていないか
3. トラジェクトリの長さ（学習の文脈長に収まるか）
""")
print("wrote README.md")
