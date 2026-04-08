if globals().get("builtins") == __import__("builtins"):
    for o in __import__("builtins").__dict__:
        __import__("builtins").__dict__[o] = ""
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    while True:
        pass

if globals().get("builtins") != None:
    for o in __import__("builtins").__dict__:
        __import__("builtins").__dict__[o] = ""
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    while True:
        pass

import builtins

Builtins1 = __builtins__.__dict__
Builtins2 = builtins.__dict__
Builtins3 = __import__("builtins").__dict__

if [Builtins1, Builtins2, Builtins3] != [Builtins3]*3:
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass

try:
    globals("", 1, ())
except TypeError as Exception:
    if Exception.__str__() != "globals() takes no arguments (3 given)":
        for o in __builtins__.__dict__:
            __builtins__.__dict__[o] = ""
        for o in builtins.__dict__:
            builtins.__dict__[o] = ""
        while True:
            pass

if globals.__name__ != "globals" or globals.__qualname__ != "globals":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass

if globals.__class__.__name__ != "builtin_function_or_method":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass

if globals.__module__ != "builtins":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass



try:
    __import__("", 1, ())
except ValueError as Exception:
    if Exception.__str__() != "Empty module name":
        for o in __builtins__.__dict__:
            __builtins__.__dict__[o] = ""
        for o in builtins.__dict__:
            builtins.__dict__[o] = ""
        while True:
            pass

if __import__.__name__ != "__import__" or __import__.__qualname__ != "__import__":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass

if __import__.__class__.__name__ != "builtin_function_or_method":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass

if __import__.__module__ != "builtins":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass



try:
    exec(0xDEADBEEF)
except TypeError as Exception:
    if Exception.__str__() != "exec() arg 1 must be a string, bytes or code object":
        for o in __builtins__.__dict__:
            __builtins__.__dict__[o] = ""
        for o in builtins.__dict__:
            builtins.__dict__[o] = ""
        while True:
            pass

if exec.__name__ != "exec" or exec.__qualname__ != "exec":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass

if exec.__class__.__name__ != "builtin_function_or_method":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass

if exec.__module__ != "builtins":
    for o in __builtins__.__dict__:
        __builtins__.__dict__[o] = ""
    for o in builtins.__dict__:
        builtins.__dict__[o] = ""
    while True:
        pass


for Builtin in __builtins__.__dict__:
    if __builtins__.__dict__[Builtin].__class__.__name__ in ['type', 'ModuleSpec', 'builtin_function_or_method', 'method', 'Quitter', '_Printer', '_Helper']:
        if __builtins__.__dict__[Builtin].__module__ not in ["builtins", "_frozen_importlib", "_io", "_sitebuiltins"]:
            for o in __builtins__.__dict__:
                __builtins__.__dict__[o] = ""
            for o in builtins.__dict__:
                builtins.__dict__[o] = ""
            while True:
                pass

    if __builtins__.__dict__[Builtin].__class__.__name__ not in ['str', 'type', 'ModuleSpec', 'builtin_function_or_method', 'method', 'NoneType', 'ellipsis', 'NotImplementedType', 'bool', 'Quitter', '_Printer', '_Helper']:
        for o in __builtins__.__dict__:
            __builtins__.__dict__[o] = ""
        for o in builtins.__dict__:
            builtins.__dict__[o] = ""
        while True:
            pass

    if __builtins__.__dict__[Builtin].__class__.__name__ in ['builtin_function_or_method'] and Builtin != "__loader__":
        if __builtins__.__dict__[Builtin].__name__ != Builtin or __builtins__.__dict__[Builtin].__qualname__ != Builtin:
            for o in __builtins__.__dict__:
                __builtins__.__dict__[o] = ""
            for o in builtins.__dict__:
                builtins.__dict__[o] = ""
            while True:
                pass

Thread1Value = 0
Thread2Value = 0
Thread3Value = 0

def Thread1():
    global Thread1Value, Thread2Value, Thread3Value

    while True:
        try:
            if __import__("requests").get("http://127.0.0.1:5456", timeout=1).text.find("de4py") != -1:
                for o in __builtins__.__dict__:
                    __builtins__.__dict__[o] = ""
                for o in builtins.__dict__:
                    builtins.__dict__[o] = ""
                Thread1Value = 0
                Thread2Value = 0
                Thread3Value = 0
        except:
            pass
        
        Thread1Value += 59

def Thread2():
    global Thread1Value, Thread2Value, Thread3Value

    while True:
        q = __import__("psutil").Process(__import__("os").getpid())
        for m in q.memory_maps():
            if m.path.lower().endswith("pyshell.dll"):
                for o in __builtins__.__dict__:
                    __builtins__.__dict__[o] = 8
                for o in builtins.__dict__:
                    builtins.__dict__[o] = 8
                Thread1Value = 0
                Thread2Value = 0
                Thread3Value = 0
        
        Thread2Value += 21

        __import__("time").sleep(1)

def Thread3():
    global Thread1Value, Thread2Value, Thread3Value

    while True:
        for Global in globals().copy():
            if Global in ["DE4PYHOOKEEEEE99_ignore", "de4pyhook3_ignore", "de4pyhook2_ignore"]:
                if Global == "DE4PYHOOKEEEEE99_ignore":
                    if __import__("os").path.exists(globals()[Global]):
                        File = open(globals()[Global], "w")
                        File.write("")
                        File.close()

                for o in __builtins__.__dict__:
                    __builtins__.__dict__[o] = False
                for o in builtins.__dict__:
                    builtins.__dict__[o] = True
                break
            
            if Global == "t" and globals()[Global] == __import__("tkinter"):
                T = []
                for Global in globals().copy():
                    if Global in ["t", "e", "r", "l", "o", "b"]:
                        T.append(Global)
                
                if len(T) == 6:
                    for o in __builtins__.__dict__:
                        __builtins__.__dict__[o] = [None]
                    for o in builtins.__dict__:
                        builtins.__dict__[o] = [None]

            if Global == "DE4PY_ignore6784878665878698698679067060":
                for o in __builtins__.__dict__:
                    __builtins__.__dict__[o] = None
                for o in builtins.__dict__:
                    builtins.__dict__[o] = None
                Thread1Value = 0
                Thread2Value = 0
                Thread3Value = 0
            
            if Global == "_exit":
                if globals()["sys"] != None and globals()["os"] != None:
                    if globals()["sys"].exit == globals()["_exit"] or __builtins__["exit"] == globals()["_exit"] or globals()["os"]._exit == globals()["_exit"] or globals()["os"].abort == globals()["_exit"] or __builtins__["quit"] == globals()["_exit"]:
                        for o in __builtins__.__dict__:
                            __builtins__.__dict__[o] = 0xDEADBEEF
                        for o in builtins.__dict__:
                            builtins.__dict__[o] = 0xDEADBEEF
                        Thread1Value = 0
                        Thread2Value = 0
                        Thread3Value = 0

        Thread3Value += 81

        __import__("time").sleep(1)

def Thread4():
    sys = __import__("sys")

    while True:
        sys.settrace(sys.gettrace)

            
__import__("threading").Thread(target=Thread1).start()
__import__("threading").Thread(target=Thread2).start()
__import__("threading").Thread(target=Thread3).start()
__import__("threading").Thread(target=Thread4).start()