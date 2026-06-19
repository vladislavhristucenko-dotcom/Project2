import platform
import subprocess
import os
if platform.system() == "Windows": 
    import winreg
def search(app_name: str):
    try:
        if platform.system() == "Windows":
            cmd_list = ["where", app_name]
        else:
            cmd_list = ["which", app_name]
            
        result=subprocess.run(cmd_list, capture_output=True, text=True)
        if result.returncode == 0:
            # Если команда отработала успешно - возвращаем первый найденный путь к приложению
            return result.stdout.splitlines()[0]
    
    except Exception as error:
        print(error)
    return None


def find_in_registry(app_name: str):
    if platform.system() != "Windows":
        return None
    try:
        # прописываем пути, где в реестре хранятся пути к приложениям
        way_list = [
            r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths",
            r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\App Paths",
        ]
        # перебираем пути 
        for way in way_list:
            try:
                # открываем нужную папку с приложениями
                dir  = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, way)
                number_file = 0
                while True:
                    # по очереди берем каждый файл из папки
                    file = winreg.EnumKey(dir, number_file)
                    # проверяем что текущий файл - тот который мы ищем
                    if app_name.lower() in file.lower():
                        # открываем найденный файл
                        path = winreg.OpenKey(dir, file)
                        # вытаскиваем файл.exe из него
                        exe_path, _ = winreg.QueryValueEx(path, None)
                        return exe_path
                    number_file += 1
            except Exception as error:
                print(error)    
    except Exception as error:
        print(error)

def find_in_start_menu(app_name: str):
    if platform.system() != "Windows":
        return None
    try: 
        start_paths = [
            # находим путь к папкам приложение в меню Пуск
            # при помощи expandvars используем специальные символы %%
            # Чтоб найти путь к APPDATA
            os.path.expandvars("%APPDATA%\Microsoft\Start Menu\Programs"),
            os.path.expandvars("%PROGRAMDATA%\Microsoft\Start Menu\Programs"),
        ]
        for path in start_paths:
            for root, _, files in os.walk(path):
                for file in files:
                    if file.lower().startswith(app_name.lower()) and file.endswith(".lnk"):
                        return os.path.join(root, file)
    except Exception as error:
        print(error)
    return None

def find_in_common_dirs(app_name: str):
    if platform.system() == "Windows":
        drives = ["C", "D", "F", "E"]
        for num in range(67,92):
            #  превращаем число в символ   
            # например букве С соответсвует число 67
           drive_letter = chr(num)
           path = f"{drive_letter}:\\"
           if os.path.exists(path):
               drives.append(path)
        base_dirs = [
            os.environ.get("ProgramFiles", ""),
            os.environ.get("ProgramFiles(x86)", ""),
            os.path.expanduser("~/AppData/Local"),
            os.path.expanduser("~/AppData/Roaming"),
        ] + drives  
        
        for base in base_dirs:
            if not os.path.exists(base):
                continue
                 
            for root, dirs, files in os.walk(base):
                for file in files:
                    
                    if file.lower() == app_name.lower() + ".exe":
                        return os.path.join(root, file)
        
    else:
        base_dirs = [
            "/usr/bin",
            "/usr/local/bin",
            "/Applications",
            "/System/Applications",
            os.path.expanduser("~/Applications")
        ] 
        for base in base_dirs:
            if not os.path.exists(base):
                continue
                 
            for file in os.listdir(base):
                if file.lower().startswith(app_name.lower()):
                    full_path = os.path.join(base, file)
                    if file.endswith(".app"):
                        app_path = os.path.join(full_path, "Contents", "MacOS")
                        if os.path.exists(app_path):
                            files = os.listdir(app_path)
                            if files: 
                                return os.path.join(app_path, files[0])
                        return full_path
                    if os.path.isfile(full_path):
                        return full_path
    return None

def find_app_path(app_name: str):
    app_name = app_name.lower().replace(".app", "").replace(".exe", "")
    path = find_in_common_dirs(app_name)
    if path:
        return path
print(find_app_path("System Settings"))           
