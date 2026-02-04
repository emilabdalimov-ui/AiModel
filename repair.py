from transformers import AutoTokenizer, AutoConfig
import os

# Используем открытую версию Llama 2 (чтобы не просило пароль)
source_model = "NousResearch/Llama-2-7b-chat-hf"
my_folder = "./MyModel"

print(f"⏳ Скачиваю файлы конфигурации для Llama 2 в папку {my_folder}...")

try:
    # 1. Скачиваем и сохраняем Токенизатор (словарь)
    tokenizer = AutoTokenizer.from_pretrained(source_model)
    tokenizer.save_pretrained(my_folder)
    print("✅ Токенизатор сохранен (tokenizer.json и другие)")

    # 2. Скачиваем и сохраняем Конфиг (инструкция)
    config = AutoConfig.from_pretrained(source_model)
    config.save_pretrained(my_folder)
    print("✅ Конфигурация сохранена (config.json)")

    print("\n🎉 УСПЕХ! Паспорт модели восстановлен.")
    print("Теперь запускай 'python chat.py'")

except Exception as e:
    print(f"\n❌ Ошибка: {e}")
    print("Проверь интернет, он нужен для скачивания конфигов.")