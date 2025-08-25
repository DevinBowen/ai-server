import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "tiiuae/falcon-7b-instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, device_map="cpu")


def generate_completion(prompt: str, max_tokens: int = 50) -> str:
    """
    Generate text completion from a prompt.
    """
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=max_tokens)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
