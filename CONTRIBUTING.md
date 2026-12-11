# 追加のしかた

1. `datasets.yaml` の `datasets:` に1件を足す（項目の意味はファイルの先頭）。件数には出典（`source`）を付ける
2. `pip install pyyaml` のうえで `python scripts/fetch_hf_meta.py` を実行し、ライセンス・言語・利用申請を HF の API から埋める（HF に無いものは手で書く）
3. ライセンスが [LICENSES.md](LICENSES.md) の表に無ければ、表に1行足す
4. `python scripts/build_readme.py` で README.md を作り直す
5. 評価の課題（Terminal-Bench 2.x）を含むと分かったものは `status: exclude` にして理由を `notes` に書く

ライセンス等は時間とともに変わるので、ときどき手順2と4を実行し直す（README の「取得日」の列が古いものから）。
