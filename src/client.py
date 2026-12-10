"""client.py — wrapper BẮT BUỘC cho mọi lời gọi VLM trong Lab 25. PROVIDED — KHÔNG SỬA.

Mọi lời gọi đi tới endpoint Qwen3-VL-4B mà nhóm host chung trên Google Colab T4
(src/Colab_Host_Qwen3_VL_4B_T4.ipynb). Cấu hình bằng 2 biến môi trường do notebook in ra:
    export VLM_BASE_URL="https://<your-subdomain>.ngrok-free.app/v1"
    export VLM_API_KEY="<group-api-key>"

Mỗi lời gọi được ghi 1 dòng vào submission/raw_traces.jsonl:
    trace_id, timestamp, stage, image_id, image_sha256, model, backend, request_params,
    prompt_sha256, raw_response, latency_ms, server_latency_ms, usage, peak_memory_mb, prev_hash, hash
`hash` tạo chuỗi băm (hash chain) — script chấm của TA kiểm tra chuỗi này; sửa tay/xoá dòng
trong raw_traces.jsonl sẽ làm gãy chuỗi và bài bị INVALID.

(Backend `mock` chỉ dùng nội bộ cho pytest; grader đánh INVALID mọi trace không phải qwen3-vl.)
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import sys
import time
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lab25.constants import DEFAULT_MODEL  # noqa: E402
from lab25.io_utils import image_to_b64, load_image, sha256_file, sha256_text  # noqa: E402

GENESIS = "0" * 64


def _canonical(record: dict) -> str:
    return json.dumps({k: v for k, v in record.items() if k != "hash"},
                      ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def chain_hash(prev_hash: str, record: dict) -> str:
    return hashlib.sha256((prev_hash + _canonical(record)).encode("utf-8")).hexdigest()


class TraceLogger:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.prev = GENESIS
        if self.path.exists():
            last = None
            with self.path.open(encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        last = line
            if last:
                self.prev = json.loads(last).get("hash", GENESIS)

    def log(self, record: dict) -> dict:
        record = dict(record)
        record["prev_hash"] = self.prev
        record["hash"] = chain_hash(self.prev, record)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        self.prev = record["hash"]
        return record


# ======================================================================= backend
class EndpointBackend:
    """Endpoint OpenAI-compatible (/v1/chat/completions) của notebook Colab.

    Gửi thêm `max_pixels` (extra_body) cho Token-Budget Sweep; server trả `lab25_metrics`
    (visual_tokens, latency_ms, peak_memory_mb) và client ghi chúng vào trace.
    """
    name = "openai"

    def __init__(self, base_url: str | None = None, api_key: str | None = None):
        from openai import OpenAI  # lazy import: pytest (mock) không cần
        url = base_url or os.environ.get("VLM_BASE_URL")
        if not url:
            raise SystemExit(
                "Chưa cấu hình endpoint VLM. Chạy src/Colab_Host_Qwen3_VL_4B_T4.ipynb trên Colab (GPU T4) rồi:\n"
                '    export VLM_BASE_URL="https://<your-subdomain>.ngrok-free.app/v1"\n'
                '    export VLM_API_KEY="<group-api-key>"\n'
                "Kiểm tra kết nối: python src/run_lab.py ping")
        self.base_url = url.rstrip("/")
        self.client = OpenAI(base_url=self.base_url, api_key=api_key or os.environ.get("VLM_API_KEY") or "none",
                             timeout=float(os.environ.get("VLM_TIMEOUT", "300")), max_retries=2)

    def chat(self, model, system, user, image_path, max_pixels, options):
        content = [{"type": "text", "text": user}]
        if image_path is not None:
            b64, _ = image_to_b64(image_path, max_pixels)
            mime = "image/png" if max_pixels else "image/jpeg"
            content.insert(0, {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}})
        resp = self.client.chat.completions.create(
            model=model, temperature=options.get("temperature", 0.0),
            max_tokens=options.get("max_tokens", 512), seed=options.get("seed", 0),
            messages=[{"role": "system", "content": system}, {"role": "user", "content": content}],
            extra_body={"max_pixels": max_pixels} if max_pixels else None,
        )
        u = resp.usage
        metrics = (getattr(resp, "model_extra", None) or {}).get("lab25_metrics") or {}
        out = {"text": resp.choices[0].message.content or "",
               "usage": {"prompt_tokens": getattr(u, "prompt_tokens", None),
                         "completion_tokens": getattr(u, "completion_tokens", None)},
               "peak_memory_mb": metrics.get("peak_memory_mb"),
               "server_latency_ms": metrics.get("latency_ms")}
        if image_path is not None and metrics.get("visual_tokens") is not None:
            out["visual_tokens"] = int(metrics["visual_tokens"])
        return out


def make_backend(name: str, base_url: str | None = None):
    if name == "openai":
        return EndpointBackend(base_url=base_url)
    if name == "mock":
        from mock_vlm import MockBackend
        return MockBackend()
    raise ValueError(f"unknown backend {name!r} (dùng endpoint Colab: backend 'openai')")


# ======================================================================= client
class VLMClient:
    """Dùng: client = VLMClient(trace_path="submission/raw_traces.jsonl")
             res = client.chat(system, user, image_path=..., stage="main", image_id="dmg_01")
             res["text"], res["latency_ms"], res["trace_id"], res["usage"]
    """

    def __init__(self, trace_path: str | Path, backend: str | None = None, model: str | None = None,
                 base_url: str | None = None):
        self.backend_name = (backend or os.environ.get("LAB25_BACKEND", "openai")).lower()
        if self.backend_name == "mock":
            self.model = "mock-vlm"  # không cho mock giả danh qwen3-vl
        else:
            self.model = model or os.environ.get("LAB25_MODEL") or DEFAULT_MODEL
        self.backend = make_backend(self.backend_name, base_url=base_url)
        self.logger = TraceLogger(trace_path)

    def chat(self, system: str, user: str, *, image_path: str | Path | None, stage: str,
             image_id: str | None, max_pixels: int | None = None, **options) -> dict:
        t0 = time.perf_counter()
        out = self.backend.chat(self.model, system, user, image_path, max_pixels, options)
        latency_ms = round((time.perf_counter() - t0) * 1000, 2)
        sent_size = None
        if image_path is not None:
            sent_size = list(load_image(image_path, max_pixels).size) if max_pixels else None
        record = {
            "trace_id": uuid.uuid4().hex[:16],
            "timestamp": _dt.datetime.now(_dt.timezone.utc).isoformat(),
            "stage": stage,
            "image_id": image_id,
            "image_sha256": sha256_file(image_path) if image_path is not None else None,
            "model": self.model,
            "backend": self.backend_name,
            "request_params": {"max_pixels": max_pixels, "sent_image_wh": sent_size,
                               **{k: v for k, v in options.items() if isinstance(v, (int, float, str))}},
            "prompt_sha256": sha256_text(system + "\n\n" + user),
            "system_prompt": system,
            "user_prompt": user,
            "raw_response": out["text"],
            "latency_ms": latency_ms,
            "server_latency_ms": out.get("server_latency_ms"),
            "usage": out.get("usage") or {},
            "peak_memory_mb": out.get("peak_memory_mb"),
        }
        if "visual_tokens" in out:
            record["usage"]["visual_tokens"] = out["visual_tokens"]
        record = self.logger.log(record)
        return {"text": out["text"], "latency_ms": latency_ms, "server_latency_ms": record["server_latency_ms"],
                "trace_id": record["trace_id"],
                "usage": record["usage"], "peak_memory_mb": record["peak_memory_mb"],
                "model": self.model}
