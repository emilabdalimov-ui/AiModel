from huggingface_hub import hf_hub_download
import os

# ID модели Mistral (умная версия)
repo_id = "TheBloke/Mistral-7B-Instruct-v0.2-GPTQ"
local_dir = "./MistralModel" 

files = [
    "config.json",
    "generation_config.json",
    "model.safetensors", 
    "quantize_config.json",
    "special_tokens_map.json",
    "tokenizer.json",
    "tokenizer_config.json",
    "tokenizer.model"
]

print(f"⏳ Начинаю скачивание Mistral в папку {local_dir}...")
print("Это займет время (около 4-5 ГБ)...")

if not os.path.exists(local_dir):
    os.makedirs(local_dir)

try:
    for filename in files:
        print(f"⬇️ Качаю {filename}...")
        hf_hub_download(
            repo_id=repo_id,
            filename=filename,
            local_dir=local_dir,
            local_dir_use_symlinks=False
        )
    print("\n✅ ГОТОВО! Всё скачалось.")
    print("Теперь иди в chat.py, меняй путь на './MistralModel' и запускай!")

except Exception as e:
    print(f"❌ Ошибка: {e}")