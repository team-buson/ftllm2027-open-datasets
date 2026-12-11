# ftllm2027-open-datasets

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

| データセット | 形式 | 件数 | 言語 | ライセンス | 利用申請 | 注意 | ライセンス等の取得日 |
|---|---|---|---|---|---|---|---|
| [nvidia/Nemotron-Terminal-Corpus](https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus) | terminal | 合成課題 264,207 件＋既存データからの変換 226,313 件 | en | cc-by-4.0 | 不要 | Qwen3-8B で Terminal-Bench 2.0 を 2.47→12.4。端末操作の形式に最も近い | 2026-12-11 |
| [publicai-dev/Trajector-SWE-20K](https://huggingface.co/datasets/publicai-dev/Trajector-SWE-20K) | swe | 20,000 セッション | en, zh | odc-by | 手動の承認 | 推論のブロックをほぼ含まない（検索の要約） | 2026-12-11 |
| [SALT-NLP/SWE-chat](https://huggingface.co/datasets/SALT-NLP/SWE-chat) | chat | 記録 1,160 万件・700 以上のリポジトリ | en, ja, zh, ko, ru, pt | odc-by | 自動の承認 | 言語の一覧に日本語が入っている。日本語の件数は未確認 | 2026-12-11 |
| [zai-org/CC-Bench-trajectories](https://huggingface.co/datasets/zai-org/CC-Bench-trajectories) | swe | 未確認 | en, zh | mit | 不要 | 未確認 | 2026-12-11 |
| [Carter2024/CoderForge-Preview](https://huggingface.co/datasets/Carter2024/CoderForge-Preview) | swe | 51K の課題から生成 | 記載なし | 記載なし | 不要 | ライセンスの記載なし。使う前に作者に確認 | 2026-12-11 |
| [prometheus04/microagent-train-v2](https://huggingface.co/datasets/prometheus04/microagent-train-v2) | terminal | 26,627 件・約 2.44 億トークン | en | other | 不要 | ライセンスが other。条件を確認 | 2026-12-11 |
| [swdq/ja-agentic-code-creative](https://huggingface.co/datasets/swdq/ja-agentic-code-creative) | terminal | 訳したバグ修正 150・創作 199・RL 用課題 100 など | 取得できず（HTTPError） | 取得できず（HTTPError） | 取得できず（HTTPError） | 日本語で作られた唯一の候補。2026-12-11 に API が認証エラー（非公開か要ログイン） | 2026-12-11 |
| [Open-SWE-Traces（NVIDIA）](https://arxiv.org/abs/2606.16038) | swe | 207,489 件・9 つのプログラミング言語 | 未確認 | 未確認 | 未確認 | データの置き場所は未確認 | 未確認 |

## 学習に入れないもの

| データセット | 形式 | 件数 | 言語 | ライセンス | 利用申請 | 注意 | ライセンス等の取得日 |
|---|---|---|---|---|---|---|---|
| [yoonholee/terminalbench-trajectories](https://huggingface.co/datasets/yoonholee/terminalbench-trajectories) | terminal | 未確認 | 記載なし | apache-2.0 | 不要 | Terminal-Bench 2.0 の課題を解いたトラジェクトリ。評価の課題と重なるので学習に入れない | 2026-12-11 |

## 使う前の確認

1. ライセンスの原文と利用申請（[LICENSES.md](LICENSES.md)）
2. 評価の課題と同じ課題名・リポジトリが入っていないか
3. トラジェクトリの長さ（学習の文脈長に収まるか）
