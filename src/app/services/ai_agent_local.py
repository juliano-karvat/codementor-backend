# src/app/services/ai_agent_local.py

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
import threading

# modelo default (flan-t5-small) — bom para CPU/pequeno
MODEL_NAME = "google/flan-t5-small"

_lock = threading.Lock()
_pipeline = None

def _init_pipeline():
    global _pipeline
    with _lock:
        if _pipeline is None:
            tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
            model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
            _pipeline = pipeline("text2text-generation", model=model, tokenizer=tokenizer)
    return _pipeline

def local_generate(prompt: str, max_length: int = 256, num_return_sequences: int = 1, do_sample: bool = False):
    """
    Gera texto localmente com transformers.
    """
    p = _init_pipeline()
    outputs = p(prompt, max_length=max_length, num_return_sequences=num_return_sequences, do_sample=do_sample)
    # outputs é lista de dicts com 'generated_text'
    if isinstance(outputs, list):
        return outputs[0]["generated_text"]
    return str(outputs)
