import json
import os

folder = "./MyModel"
file_path = os.path.join(folder, "quantize_config.json")

# ЭТО ТОЧНАЯ КОПИЯ ФАЙЛА С HUGGING FACE
# Мы добавляем сюда вообще всё, чтобы он не жаловался на null/None
config_data = {
    "bits": 4,
    "damp_percent": 0.01,
    "desc_act": True,
    "group_size": 128,
    "model_file_base_name": "model",
    "model_name_or_path": "TheBloke/Llama-2-7b-Chat-GPTQ",
    "quant_method": "gptq",
    "sym": True,
    "true_sequential": True
}

try:
    if not os.path.exists(folder):
        os.makedirs(folder)
        
    # Записываем файл
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(config_data, f, indent=4)
        
    print(f"✅ Файл создан: {file_path}")
    print("Внутри написано: TheBloke/Llama-2-7b-Chat-GPTQ")
    
except Exception as e:
    print(f"❌ Ошибка: {e}")