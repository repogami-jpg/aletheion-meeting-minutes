<div align="center">

# 📝 Aletheion Local Meeting Minutes

**社外秘の会議・講義をクラウドへ送らずに、議事録・決定事項・ToDo・未決事項を自動整理するローカル AI アプリ**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Local LLM](https://img.shields.io/badge/LLM-PLaMo--3%20%2F%20Gemma--4-22c55e)
![License](https://img.shields.io/badge/License-MIT-22c55e)

[English README](README.en.md)

<br/>

![Demo](docs/real_demo.gif)

</div>

---

## ✨ 特徴

- **完全ローカル＆プライバシー最優先**: 機密会議・社内打ち合わせのログを一切外部送信しません。
- **4セクション自動構造化**: 発言ログから「議事録サマリー / 決定事項 / ToDoリスト / 未決事項」を整理。
- **Markdown ワンクリック保存**: Notion / GitHub / Slack / Obsidian にそのまま貼り付け可能。
- **追加 GUI パッケージ不要**: Python 標準 `tkinter` で高速起動。

## 📊 クラウド議事録ツールとの比較

| 項目 | クラウド議事録サービス | Aletheion Meeting Minutes |
|---|---|---|
| 機密情報の安全性 | 外部サーバー保存 | **PC内のみで処理** |
| コスト | 月額課金 / 時間制限 | **0円・時間無制限** |
| 出力形式 | サービス独自形式 | **標準 Markdown (`.md`)** |

## 🚀 クイックスタート

### 1 クリック起動（Windows）
```text
run_all.bat
```

## 🔧 動作要件

- **OS**: Windows 10 / 11
- **Python**: 3.10 以上
- **バックエンド**: Aletheion Suite Core Server (`http://127.0.0.1:8080`)
- **ローカル LLM**: PLaMo-3 (`:5001`) または Gemma-4 (`:5002`)

## 🗺 ロードマップ

- [x] 話者付きログからの議事録・ToDo自動抽出 GUI
- [x] Markdown 保存機能
- [ ] マイク録音・音声ファイルからの自動文字起こし連携
- [ ] 過去の会議履歴の検索・比較機能
- [ ] 配布用スタンドアロン `.exe` パッケージ

## 📄 ライセンス

MIT License
