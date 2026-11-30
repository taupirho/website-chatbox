---
title: Business PDF Chat POC
emoji: 💬
colorFrom: green
colorTo: blue
sdk: docker
app_port: 7860
---

# Business PDF Chat POC

One Docker Space runs a FastAPI backend, PDF retrieval, a small CPU language
model and the chat interface. No inference-provider API key is used.

The included business.pdf describes a FICTIONAL business for testing.
Replace it with an approved public business document before using this with customers.
Files in a public Space repository, including the PDF, are publicly readable.

Upload README.md, Dockerfile, requirements.txt, rag.py, app.py, download_models.py,
business.pdf and static/index.html, preserving the static folder.
Choose Docker / Blank and CPU Basic in Hugging Face Spaces.
Check your account's eligibility: current HF documentation says new compute
Spaces require a paid plan even though CPU Basic has no hourly hardware fee.

Wait for the build and startup to complete. /healthz returns status ready.
Model files download during the build; the PDF index is rebuilt in RAM at startup.
No persistent disk, vector database or external AI API is required.

Optional Space Variables:
- MIN_SCORE: initial similarity cutoff, default 0.30. Calibrate on your own PDF.
- TORCH_THREADS: CPU inference threads, default 2.

Questions are independent; no conversation history is sent or stored.
Retrieved passages are shown as reference material, not verified citations.
The small model can make mistakes. This is a POC, not a production support service.
