from __future__ import annotations
import json
import re
from pathlib import Path
from typing import Iterable
from .schemas import QAExample, RunRecord

def normalize_answer(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

def load_dataset(path: str | Path) -> list[QAExample]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    examples = []
    for item in raw:
        if "_id" in item and "question" in item:
            # Auto-convert from HotpotQA format
            context_chunks = []
            for title, sentences in item.get("context", []):
                context_chunks.append({"title": title, "text": " ".join(sentences)})
            examples.append(QAExample.model_validate({
                "qid": item["_id"],
                "difficulty": item.get("level", "medium"),
                "question": item["question"],
                "gold_answer": item["answer"],
                "context": context_chunks
            }))
        else:
            examples.append(QAExample.model_validate(item))
    
    # Giới hạn 100 câu hỏi để tránh tốn quá nhiều thời gian/chi phí khi dùng test set lớn
    if len(examples) > 100:
        examples = examples[:100]
    return examples

def save_jsonl(path: str | Path, records: Iterable[RunRecord]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(record.model_dump_json() + "\n")
