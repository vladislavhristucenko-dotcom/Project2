import edge_tts
import asyncio
import pygame, time, os
import threading

pygame.mixer.init()

def speak_task(text: str):
    time_text = f"voice_{int(time.time())}.mp3"
    try:
        async def generate():
            # генерируем из текста голос и сохраняем в переменную
            voice_file = edge_tts.Communicate(text, "uk-UA-OstapNeural")
            # сохраняем голос как файл со своим названием (текущее время)
            await voice_file.save(time_text)
        # создаем event_loop
        event_loop = asyncio.new_event_loop()
        # ставим текущий event_loop
        asyncio.set_event_loop(event_loop)
        # запускаем асинхронную функцию и ждем её завершения
        event_loop.run_until_complete(generate()) 
        event_loop.close()

        pygame.mixer.music.load(time_text)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
            
        pygame.mixer.music.stop()
        pygame.mixer.music.unload()


        if os.path.exists(time_text):
            os.remove(time_text)




    except Exception as error:
        print(error)
    

def speak_thread(text:str):
    # создаем поток для озвучивания текста
    threading.Thread(target=speak_task, args=(text,), daemon=True).start()





