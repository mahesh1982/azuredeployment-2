from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from huggingface_hub import login
from dotenv import load_dotenv
import os
load_dotenv()
HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")
login(HUGGINGFACEHUB_API_TOKEN)

MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.2"  # or use a lighter model

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, device_map="auto")
generator = pipeline("text-generation", model=model, tokenizer=tokenizer)

def get_response(prompt: str, max_tokens: int = 100) -> str:
    result = generator(prompt, max_new_tokens=max_tokens)[0]["generated_text"]
    return result.strip()