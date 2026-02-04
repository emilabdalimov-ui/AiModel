from huggingface_hub import hf_hub_download
import os

repo_id = "TheBloke/Llama-2-7b-Chat-GPTQ"
local_dir = "./MyModel"

# Список файлов, которые нужны для запуска (БЕЗ model.safetensors)
files_to_fetch = [
    "config.json",
    "generation_config.json",
    "quantize_config.json",
    "special_tokens_map.json",
    "tokenizer.json",
    "tokenizer_config.json",
    "tokenizer.model"
]

print(f"🧹 Чищу старые конфиги и качаю РОДНЫЕ от {repo_id}...")

try:
    for filename in files_to_fetch:
        print(f"⬇️ Скачиваю {filename}...")
        hf_hub_download(
            repo_id=repo_id,
            filename=filename,
            local_dir=local_dir,
            local_dir_use_symlinks=False
        )
    
    print("\n✅ ВСЁ СКАЧАНО! Теперь у тебя оригинальный паспорт модели.")
    print("Запускай chat.py")

except Exception as e:
    print(f"\n❌ Ошибка: {e}")