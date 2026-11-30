"""Gradio ZeroGPU application with a custom business website."""
import spaces  # Import before torch/transformers for ZeroGPU support.
import html
import logging
import os
from pathlib import Path

import gradio as gr
from rag import BusinessRAG, UNKNOWN

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
log = logging.getLogger(__name__)
engine = BusinessRAG(ROOT / "business.pdf", device=os.getenv("MODEL_DEVICE", "cuda"))
if engine.blank_pages:
    log.warning("PDF pages with no extracted text: %s", engine.blank_pages)


@spaces.GPU(duration=30)
def generate(question, sources):
    return engine.generate(question, sources)


def answer(question):
    question = question.strip()
    if not question or len(question) > 1000:
        raise gr.Error("Please enter a question of 1–1000 characters.")
    sources = engine.retrieve(question)
    if not sources:
        return {"answer": UNKNOWN, "sources": []}
    return generate(question, sources)


website = (ROOT / "static" / "index.html").read_text(encoding="utf-8")
css = """
.gradio-container {max-width:none!important; padding:0!important;}
.main, .wrap, .block {padding:0!important; gap:0!important;}
footer {display:none!important;}
#website {border:0; padding:0;}
"""
with gr.Blocks(title="Cedar Workshop", css=css, analytics_enabled=False) as demo:
    gr.HTML('<iframe title="Cedar Workshop website" style="width:100%;height:100dvh;border:0;display:block" '
            'srcdoc="' + html.escape(website, quote=True) + '"></iframe>', elem_id="website")
    question = gr.Textbox(visible=False)
    result = gr.JSON(visible=False)
    submit = gr.Button(visible=False)
    submit.click(answer, inputs=question, outputs=result, api_name="answer",
                 concurrency_limit=1, concurrency_id="business-model")

demo.queue(max_size=16, default_concurrency_limit=1)
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860,
                allowed_paths=[str(ROOT / "business.pdf")], show_error=False)
