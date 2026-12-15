"""Опыт 1: одна и та же фраза на русском и английском через токенизатор.

Запуск: python experiment_01_tokenization.py
Результаты пишутся в results/experiment_01.md и results/experiment_01.json
"""
import json
from pathlib import Path

import tiktoken

PHRASES = {
    "en": "I would like to learn how large language models work.",
    "ru": "Я хотел бы узнать, как работают большие языковые модели.",
}
ENCODINGS = ["cl100k_base", "o200k_base"]

OUT_DIR = Path(__file__).parent / "results"


def run():
    results = []
    for enc_name in ENCODINGS:
        enc = tiktoken.get_encoding(enc_name)
        for lang, text in PHRASES.items():
            ids = enc.encode(text)
            pieces = [enc.decode_single_token_bytes(i).decode("utf-8", errors="replace") for i in ids]
            results.append(
                {
                    "encoding": enc_name,
                    "lang": lang,
                    "text": text,
                    "chars": len(text),
                    "utf8_bytes": len(text.encode("utf-8")),
                    "tokens": len(ids),
                    "chars_per_token": round(len(text) / len(ids), 2),
                    "token_ids": ids,
                    "pieces": pieces,
                }
            )
    return results


def to_markdown(results):
    lines = ["# Опыт 1: токенизация одной фразы на русском и английском", ""]
    lines += ["Библиотека: `tiktoken` " + tiktoken.__version__, ""]
    lines += ["| Кодировка | Язык | Символов | Байт UTF-8 | Токенов | Символов/токен |", "|---|---|---|---|---|---|"]
    for r in results:
        lines.append(
            f"| {r['encoding']} | {r['lang']} | {r['chars']} | {r['utf8_bytes']} | {r['tokens']} | {r['chars_per_token']} |"
        )
    lines.append("")
    by = {(r["encoding"], r["lang"]): r for r in results}
    for enc in ENCODINGS:
        ratio = by[(enc, "ru")]["tokens"] / by[(enc, "en")]["tokens"]
        lines.append(f"- `{enc}`: русская фраза даёт в {ratio:.2f} раза больше токенов, чем английская.")
    lines.append("")
    for r in results:
        lines += [f"## {r['encoding']} / {r['lang']}", "", f"Текст: {r['text']}", ""]
        lines.append("Токены: " + " | ".join(repr(p) for p in r["pieces"]))
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    res = run()
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "experiment_01.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    md = to_markdown(res)
    (OUT_DIR / "experiment_01.md").write_text(md, encoding="utf-8")
    print(md)
