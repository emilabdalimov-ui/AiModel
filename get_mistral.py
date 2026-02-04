from huggingface_hub import hf_hub_download
import os

# Используем квантованную версию от TheBloke (проверенная классика)
repo_id = "TheBloke/Mistral-7B-Instruct-v0.2-GPTQ"
local_dir = "./MistralModel"  # Качаем в отдельную папку

files = [
    "config.json",
    "generation_config.json",
    "model.safetensors",       # Самый жирный файл
    "quantize_config.json",
    "special_tokens_map.json",
    "tokenizer.json",
    "tokenizer_config.json",
    "tokenizer.model"
]

print(f"⏳ Начинаю скачивание Mistral 7B в папку {local_dir}...")
print("Это займет время (около 4-5 ГБ). Можешь пока попить чай.")

try:
    if not os.path.exists(local_dir):
        os.makedirs(local_dir)

    for filename in files:
        print(f"⬇️ Качаю {filename}...")
        hf_hub_download(
            repo_id=repo_id,
            filename=filename,
            local_dir=local_dir,
            local_dir_use_symlinks=False
        )
    
    print("\n✅ ГОТОВО! Mistral скачана.")
    print("Теперь меняй путь в chat.py на './MistralModel'")

except Exception as e:
    print(f"\n❌ Ошибка скачивания: {e}")