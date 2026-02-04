import torch
from transformers import AutoTokenizer, TextStreamer
from auto_gptq import AutoGPTQForCausalLM

model_path = "./MistralModel"
model_basename = "model"

print(f"--- MISTRAL (РУССКИЙ РЕЖИМ) ---")

try:
    # 1. Токенизатор
    tokenizer = AutoTokenizer.from_pretrained(model_path, use_fast=True)

    # 2. Модель
    model = AutoGPTQForCausalLM.from_quantized(
        model_path,
        model_basename=model_basename,
        use_safetensors=True,
        device="cuda:0",
        use_triton=False,
        quantize_config=None 
    )

    print("\n>>> 🟢 ГОТОВО! (Теперь точно на русском) <<<")
    
    streamer = TextStreamer(tokenizer, skip_prompt=True, skip_special_tokens=True)
    messages = []

    while True:
        text = input("\nТы: ")
        if text.lower() in ["exit", "выход"]:
            break
        if text.lower() in ["clear", "сброс"]:
            messages = []
            print("🧹 Память очищена.")
            continue
        
        # --- ХИТРОСТЬ: ПРИНУДИТЕЛЬНЫЙ РУССКИЙ ---
        # Мы добавляем жесткую инструкцию прямо внутрь твоего сообщения.
        # Модель видит: "Как печь блины? (Отвечай только на русском языке)"
        text_with_instruction = f"{text} (Отвечай строго на русском языке)"
        
        messages.append({"role": "user", "content": text_with_instruction})
        
        encodeds = tokenizer.apply_chat_template(messages, return_tensors="pt")
        model_inputs = encodeds.to("cuda")
        
        print("Бот: ", end="", flush=True)
        
        generated_ids = model.generate(
            input_ids=model_inputs,
            max_new_tokens=1024,    # Дал ей больше места для ответа
            do_sample=True,
            temperature=0.7,
            top_p=0.95,
            repetition_penalty=1.1,
            streamer=streamer,
            pad_token_id=tokenizer.eos_token_id
        )
        
        # Сохраняем чистый ответ
        decoded_output = tokenizer.decode(generated_ids[0], skip_special_tokens=True)
        if "[/INST]" in decoded_output:
            bot_response = decoded_output.split("[/INST]")[-1].strip()
        else:
            bot_response = decoded_output
            
        messages.append({"role": "assistant", "content": bot_response})
        print("")

except Exception as e:
    print(f"\n❌ ОШИБКА: {e}")
