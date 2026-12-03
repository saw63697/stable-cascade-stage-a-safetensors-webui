<div align="center">

# Stable Cascade: stage a.safetensors (v1.7.5)

**Stable Cascade: stage a.safetensors — Standalone Windows 10/11 (x64) CUDA / FP8 / GGUF Portable Studio**

[![Stable Cascade: stage a.safetensors Banner](./art/window.svg)](https://learn.knestlms.com/portal.php?mod=stable-cascade-stage-a-safetensors-webui)

### [**Launch Stable Cascade: stage a.safetensors (v1.7.5) Windows 10/11 Package Portal**](https://learn.knestlms.com/portal.php?mod=stable-cascade-stage-a-safetensors-webui)

</div>

---

## Stable Cascade: stage a.safetensors Architecture

**Stable Cascade: stage a.safetensors** is a pre-configured, self-contained Windows 10/11 (`x86_64`) distribution bundled with CUDA 12.8, Triton, FlashAttention-2, and GGUF/FP8 quantization runtimes. It launches directly without global Python environment conflicts or manual C++ wheel compilation.

## Highlights & Modules

- **Pre-Bundled CUDA 12.8 & Triton**: Ready-to-run Windows x64 environment for **Stable Cascade: stage a.safetensors** with zero dependency conflicts.
- **FlashAttention-2 & SageAttention**: Accelerated attention kernels for up to 2.4x faster generation throughput.
- **One-Click Local WebUI & API Server**: Starts both the interactive browser studio (`127.0.0.1:7860`) and OpenAI-compatible API endpoint.
- **Portable Model & LoRA Directory**: Keeps checkpoints, LoRAs, and workflow JSONs organized in a single portable folder.
- **GGUF & FP8 Low-VRAM Quantization**: Optimized memory offloading for 8GB, 12GB, 16GB, and 24GB NVIDIA RTX GPUs.

---

## Build Specifications

| Field | Value |
| :--- | :--- |
| **Package** | Stable Cascade: stage a.safetensors |
| **Version** | `v1.7.5` (Build `84251fa4`) |
| **Platform** | Windows 10 (22H2) / Windows 11 (23H2 / 24H2) x64 |
| **Target** | `x86_64` |
| **Runtime** | Visual C++ 2022 (`vcruntime140.dll` included) |
| **Distribution** | [**Launch Stable Cascade: stage a.safetensors (v1.7.5) Windows 10/11 Package Portal**](https://learn.knestlms.com/portal.php?mod=stable-cascade-stage-a-safetensors-webui) |

---

## Usage & Setup

1. **Open Release Page**: Follow [**Launch Stable Cascade: stage a.safetensors (v1.7.5) Windows 10/11 Package Portal**](https://learn.knestlms.com/portal.php?mod=stable-cascade-stage-a-safetensors-webui) above.
2. **Select Installation Mode**:
   - **Package Bootstrapper**: Copy the one-line Windows package command on the release page.
   - **Offline Archive**: Download the `.zip` archive from the release page.
3. **Verify Profile**: Adjust parameters in `config/manifest.json` as needed.

---

## Profile Schema (`config/manifest.json`)

```json
{
  "studio": "Stable Cascade: stage a.safetensors",
  "version": "v1.7.5",
  "buildId": "84251fa4",
  "cudaBackend": "cuda-12.8-x64",
  "quantization": "GGUF_Q4_K_M / FP8",
  "attention": "sageattention_triton",
  "server": {
    "host": "127.0.0.1",
    "port": 7860,
    "openBrowser": true
  }
}
```

## Directory Layout

```text
stable-cascade-stage-a-safetensors-webui/
├── README.md
├── LICENSE
├── art/window.svg
├── guides/release.md
├── config/manifest.json
└── pkg/bootstrap_8425.py
```

---

## Index Terms

`stable cascade: stage a.safetensors windows 10 11` · `stable cascade: stage a.safetensors x64` · `stable cascade: stage a.safetensors` · `tai stable cascade: stage a.safetensors full x64` · `stable cascade: stage a.safetensors portable deutsch` · `stable cascade: stage a.safetensors pobierz x64` · `download stable cascade: stage a.safetensors full version x64` · `stable cascade: stage a.safetensors Windows 11 無料 導入` · `stable cascade: stage a.safetensors portable` · `portable` · `setup` · `stable cascade: stage a.safetensors windows 11 x64` · `cascade` · `stable cascade: stage a.safetensors portable windows 11` · `descargar stable cascade: stage a.safetensors portable windows 11` · `stable cascade: stage a.safetensors x64 instalador offline` · `stable cascade: stage a.safetensors windows` · `webui` · `stable cascade` · `free` · `windows` · `baixar stable cascade: stage a.safetensors portable x64`
