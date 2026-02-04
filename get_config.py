from huggingface_hub import hf_hub_download
import os

# Папка, куда качаем
local_dir = "./MyModel"

print(f"⏳ Ищу недостающий файл quantize_config.json...")

try:
    # Скачиваем именно конфиг квантования
    hf_hub_download(
        repo_id="TheBloke/Llama-2-7b-Chat-GPTQ",
        filename="quantize_config.json",
        local_dir=local_dir,
        local_dir_use_symlinks=False
    )
    print("\n✅ Файл скачан! Теперь 'паспорт' модели полный.")
    print("Запускай python chat.py")

except Exception as e:
    print(f"\n❌ Ошибка скачивания: {e}")