# Stable Cascade: stage a.safetensors (v1.7.5) — Portable CUDA / FP8 Inference Launcher (build 84251fa4)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "Stable Cascade: stage a.safetensors",
    "version": "v1.7.5",
    "build_id": "84251fa4",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7872,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
