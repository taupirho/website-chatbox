"""Cache public model weights while building the image, not per question."""
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForCausalLM, AutoTokenizer

SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2", device="cpu")
AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
print("Model downloads complete.")
