import torch
print(f"Python версия: {torch.__version__}")
print(f"CUDA доступна: {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"Видеокарта: {torch.cuda.get_device_name(0)}")
    print("Всё настроено идеально! Можно грузить модель.")
else:
    print("Внимание! Видеокарта не видится (работаем на процессоре).")