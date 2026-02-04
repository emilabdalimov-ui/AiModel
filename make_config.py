import json
import os

folder = "./MyModel"
file_path = os.path.join(folder, "quantize_config.json")

# ИСПРАВЛЕННЫЕ настройки
config_data = {
    "bits": 4,
    "group_size": 128,
    "damp_percent": 0.01,
    "desc_act": True,
    "sym": True,
    "true_sequential": True,
    "model_name_or_path": "MyModel",  # <--- БЫЛО None, СТАЛО СТРОКА
    "model_file_base_name": "model",
    "quant_method": "gptq"
}

try:
    if not os.path.exists(folder):
        os.makedirs(folder)
        
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(config_data, f, indent=4)
        
    print(f"✅ Файл ИСПРАВЛЕН: {file_path}")
    print("Теперь ошибка 'not a string' исчезнет.")
    
except Exception as e:
    print(f"❌ Ошибка: {e}")