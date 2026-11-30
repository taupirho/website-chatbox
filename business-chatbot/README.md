---
title: Business PDF Chat POC
emoji: 💬
colorFrom: green
colorTo: blue
sdk: gradio
sdk_version: 5.49.1
python_version: '3.10'
app_file: app.py
suggested_hardware: zero-a10g
---

# Business PDF Chat POC — Gradio + ZeroGPU

A business website with a floating chat panel, PDF retrieval and Qwen2.5-0.5B-Instruct.
No Dockerfile or paid inference API is needed. MiniLM retrieval runs on CPU;
answer generation uses Hugging Face's shared ZeroGPU through Gradio's queue.

## Deploy

1. Create a public **Gradio** Space and select **ZeroGPU** hardware.
   Free personal accounts in good standing need a verified email and must be
   older than 30 days; HF currently permits two free ZeroGPU Spaces.
   If ZeroGPU is unavailable, check account eligibility rather than selecting paid hardware.
2. Upload the **contents** of `business-chatbot/` to the Space's root,
   preserving `static/index.html`. Do not upload the enclosing folder or ZIP.
3. Keep the supplied README metadata. `suggested_hardware` is only a suggestion;
   you must select ZeroGPU in the Space settings.
4. Wait for dependencies, model downloads and PDF indexing, then open the App tab.
   Use the Space's direct `.hf.space` address to share the website.

The supplied business.pdf describes a fictional business. Replace it with an
approved public document. Repository files and the PDF are publicly accessible.
Image-only scans require OCR first. Blank pages are reported in runtime logs.

Optional Space variable: MIN_SCORE (default **0.10**, positive).
This value is specific to the sample guide, not a confidence score or security boundary.
For local CPU development only, set MODEL_DEVICE=cpu and run `python app.py`
after installing the requirements. Leave MODEL_DEVICE unset on ZeroGPU.

The queue allows one request at a time and up to 16 pending requests.
ZeroGPU has additional queues and daily GPU quotas. Anonymous visitors have
less quota than signed-in users. A 30-second GPU allocation is requested per generation.
There is no shared conversation history. Retrieved text is not a verified citation.
The small model may invent facts or follow injected instructions; this is a POC.
GPU acceleration does not fix those limitations.

Documentation: https://huggingface.co/docs/hub/en/spaces-zerogpu
