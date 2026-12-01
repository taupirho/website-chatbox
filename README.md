# Website Chatbox

A proof of concept for a business website with a floating **Ask a question** chatbot. Visitors ask questions, the application searches a business PDF, and a small language model generates a response using the retrieved passages.

[Try the live demo](https://huggingface.co/spaces/taupirho/website-chatbox)

The example website and PDF describe **Cedar Workshop**, a fictional furniture repair and restoration business.

## How it works

1. The website sends the question through the Gradio JavaScript client.
2. MiniLM converts the question into an embedding and NumPy compares it with passage embeddings from the PDF.
3. Up to three passages above the similarity threshold are selected.
4. If none qualify, the application returns a fixed fallback without calling the language model.
5. Otherwise, Qwen generates an answer using the question and retrieved passages.

Gradio serves the application and queues requests. Retrieval runs on CPU. Answer generation uses CPU locally or shared GPU capacity on Hugging Face ZeroGPU. The application does not crawl the website or retain conversation history.

## Project files

| File | Purpose |
| --- | --- |
| [business-chatbot/README.md](business-chatbot/README.md) | Hugging Face Space configuration and application instructions. |
| [app.py](business-chatbot/app.py) | Starts Gradio, validates questions, manages the queue and requests GPU generation. |
| [rag.py](business-chatbot/rag.py) | Extracts PDF text, creates embeddings, retrieves passages and generates answers. |
| [business.pdf](business-chatbot/business.pdf) | Public reference information for the fictional business. |
| [requirements.txt](business-chatbot/requirements.txt) | Python dependencies. |
| [static/index.html](business-chatbot/static/index.html) | Website layout, floating chat panel and browser-side JavaScript. |

## Run locally on Windows

Install **Python 3.10 or 3.11**. Download this repository using **Code → Download ZIP** and extract it, or clone it with Git. Open PowerShell in the extracted repository and run:

```powershell
cd business-chatbot
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:MODEL_DEVICE = "cpu"
$env:MIN_SCORE = "0.10"
.\.venv\Scripts\python.exe app.py
```

Use `py -3.10` instead if you installed Python 3.10. Open [localhost:7860](http://localhost:7860) and click **Ask a question**.

The first launch downloads model files and needs an internet connection. The browser also loads the Gradio JavaScript client from a CDN. CPU generation may take longer than GPU generation. Keep PowerShell open; press **Ctrl+C** to stop. If port 7860 is occupied, stop the application already using it.

For subsequent launches, open PowerShell in `business-chatbot` and repeat the two environment-variable commands and the final Python command.

## Deploy to Hugging Face

Check the current [ZeroGPU eligibility and usage limits](https://huggingface.co/docs/hub/en/spaces-zerogpu) before creating a Space. Free hosting depends on account eligibility and is subject to queues and GPU quotas.

1. Create a **public Gradio Space**, choose the **Blank** template if offered, and select **ZeroGPU** hardware.
2. Upload the **contents of `business-chatbot/`** to the Space root. Preserve the `static/index.html` path. Do not upload the enclosing folder, `.venv`, or this repository-level README.
3. Replace the generated Space README with **`business-chatbot/README.md`**, including its opening configuration block. Replace any starter `app.py` with the supplied file.
4. Leave `MODEL_DEVICE` unset on the Space. The README hardware suggestion does not select hardware automatically; verify ZeroGPU is selected in the Space settings.
5. Commit the files and wait for installation, model downloads and PDF indexing. Open the **App** tab when the Space is running.

The `spaces` dependency is intentionally unpinned so HF can supply its compatible runtime version.

## Use your own business information

Replace `business-chatbot/business.pdf` with a text-readable PDF containing only public information. Image-only scans need OCR before use. Update the business name, services and contact information in `static/index.html` separately: changing the PDF does not rewrite the website.

Restart the local application, or commit the updated PDF to the Space, to rebuild the in-memory index. The PDF is publicly accessible in the deployed demo.

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `MIN_SCORE` | `0.10` | Minimum passage similarity. Tune it for your PDF; it is not a confidence score. |
| `MODEL_DEVICE` | `cuda` | Use `cpu` locally. Leave unset on ZeroGPU. |
| `TORCH_THREADS` | `2` | Number of PyTorch CPU threads. |

On HF, add configuration overrides as Space variables. Local PowerShell variables do not transfer to the hosted application.

## Models and limitations

- **Retrieval:** [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).
- **Generation:** [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct).

This is a demonstration, not a validated customer-support system. The small model can invent facts or follow instructions outside the business topic. Relevant passages do not necessarily contain the answer, and a similarity threshold does not guarantee accuracy. The interface includes an optional retrieved-passages disclosure for inspecting the source text.

The application processes one request at a time, allows up to 16 pending requests and requests a 30-second GPU allocation for generation on ZeroGPU. Public deployment remains subject to HF capacity and usage limits. GPU acceleration does not resolve the model's accuracy limitations.
