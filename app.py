"""02_meeting_minutes: ローカル会議議事録アプリ（独立GUI）。

Aletheion Suite Core Server (http://127.0.0.1:8080) と連携し、
会議・講義ログから議事録・決定事項・ToDo・未決事項を生成する。
"""

from __future__ import annotations

import json
import tkinter as tk
import urllib.error
import urllib.request
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, ttk

SERVER_URL = "http://127.0.0.1:8080"


class MeetingMinutesApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Aletheion ローカル会議議事録 AI")
        self.geometry("900x680")
        self._build_ui()

    def _build_ui(self) -> None:
        frame = ttk.Frame(self, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)

        row1 = ttk.Frame(frame)
        row1.pack(fill=tk.X, pady=(0, 6))
        ttk.Label(row1, text="会議タイトル:").pack(side=tk.LEFT)
        self.title_var = tk.StringVar(value="定例ミーティング")
        ttk.Entry(row1, textvariable=self.title_var, width=40).pack(side=tk.LEFT, padx=6)

        ttk.Label(frame, text="発言ログ（話者付きテキスト）").pack(anchor=tk.W)
        self.transcript_box = scrolledtext.ScrolledText(frame, height=11)
        self.transcript_box.pack(fill=tk.BOTH, expand=False, pady=4)
        self.transcript_box.insert("1.0", "Alice: Let's finalize the release schedule.\nBob: I will finish the tests by Friday.\n")

        btn_row = ttk.Frame(frame)
        btn_row.pack(fill=tk.X, pady=6)
        ttk.Button(btn_row, text="議事録・ToDoを生成", command=self.generate).pack(side=tk.LEFT, padx=4)
        ttk.Button(btn_row, text="Markdown保存...", command=self.save_md).pack(side=tk.LEFT, padx=4)
        self.status_var = tk.StringVar(value="待機中")
        ttk.Label(btn_row, textvariable=self.status_var).pack(side=tk.RIGHT)

        ttk.Label(frame, text="生成結果（議事録 / 決定事項 / ToDo / 未決事項）").pack(anchor=tk.W)
        self.output_box = scrolledtext.ScrolledText(frame, height=16)
        self.output_box.pack(fill=tk.BOTH, expand=True, pady=4)

    def generate(self) -> None:
        transcript = self.transcript_box.get("1.0", tk.END).strip()
        if not transcript:
            messagebox.showwarning("入力不足", "発言ログを入力してください。")
            return
        self.status_var.set("議事録生成中...")
        self.update_idletasks()
        payload = json.dumps(
            {
                "transcript": transcript,
                "meeting_title": self.title_var.get().strip() or "無題の会議",
                "target_lang": "ja",
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            f"{SERVER_URL}/api/apps/meeting-note",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            self.output_box.delete("1.0", tk.END)
            self.output_box.insert("1.0", data.get("minutes_markdown", ""))
            self.status_var.set(f"完了 (LLM: {data.get('provider_used', '-')})")
        except urllib.error.URLError as exc:
            self.status_var.set("接続エラー")
            messagebox.showerror("接続エラー", f"コアサーバー ({SERVER_URL}) に接続できません。\n{exc}")
        except Exception as exc:
            self.status_var.set("エラー")
            messagebox.showerror("エラー", str(exc))

    def save_md(self) -> None:
        content = self.output_box.get("1.0", tk.END).strip()
        if not content:
            return
        path = filedialog.asksaveasfilename(defaultextension=".md", filetypes=[("Markdown", "*.md"), ("テキスト", "*.txt")])
        if path:
            Path(path).write_text(content, encoding="utf-8")
            messagebox.showinfo("保存完了", f"保存しました:\n{path}")


if __name__ == "__main__":
    MeetingMinutesApp().mainloop()
