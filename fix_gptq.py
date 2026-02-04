from transformers import AutoTokenizer, AutoConfig
import os

# Используем конфиг от TheBloke (король сжатых моделей)
# Скорее всего у тебя Llama-2-7b-Chat-GPTQ
source_model = "TheBloke/Llama-2-7b-Chat-GPTQ"
my_folder = "./MyModel"

print(f"⏳ Скачиваю GPTQ-конфиги в папку {my_folder}...")

try:
    # Качаем конфиг
    config = AutoConfig.from_pretrained(source_model)
    config.save_pretrained(my_folder)
    
    # Качаем токенизатор
    tokenizer = AutoTokenizer.from_pretrained(source_model)
    tokenizer.save_pretrained(my_folder)

    print("\n✅ ГОТОВО! Правильный паспорт сохранен.")
    print("Теперь запускай python chat.py")

except Exception as e:
    print(f"\n❌ Ошибка: {e}")