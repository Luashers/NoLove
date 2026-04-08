import os
import ast
import sys
import math
import time
import zlib
import base64
import random
import pystyle
import threading

if os.name != "nt":
    print("[!] Fatal error: Unsupported OS.")
    os._exit(1)

class Locales:
    Style = pystyle.Colors.white_to_red

    TitleAnimationFrame1 = f""
    TitleAnimationFrame2 = f"NoLove // Добро пожаловать, {os.getenv("username")}."
    TitleAnimationFrame3 = f" v1.2"
    Logo = """
$$\\   $$\\             $$\\                                    
$$$\\  $$ |            $$ |                                   
$$$$\\ $$ | $$$$$$\\    $$ |      $$$$$$\\ $$\\    $$\\  $$$$$$\\  
$$ $$\\$$ |$$  __$$\\   $$ |     $$  __$$\\\\$$\\  $$  |$$  __$$\\ 
$$ \\$$$$ |$$ /  $$ |  $$ |     $$ /  $$ |\\$$\\$$  / $$$$$$$$ |
$$ |\\$$$ |$$ |  $$ |  $$ |     $$ |  $$ | \\$$$  /  $$   ____|
$$ | \\$$ |\\$$$$$$  |  $$$$$$$$\\\\$$$$$$  |  \\$  /   \\$$$$$$$\\ 
\\__|  \\__| \\______/   \\________|\\______/    \\_/     \\_______|


"""

    SelectAnFile = "Выберите файл для обфускации"
    FileNotFound = "Файл не найден"
    InvalidExtension = "Не верное расширение для файла, должно быть (.py/.pyw)"
    ObfuscationStart = "Начинаем обфусцирование файла, это может занять немного времени"
    FailedToReadFile = "Не удалось прочитать файл, попробуйте заново"
    ObfuscationSuccessfull = "Файл был успешно обфусцирован"
    UnableToWrite = "Не удаеться записать файл"
    FileSavedAs = "Файл был успешно сохранен, как"

class Animations:
    _LoadingState = False

    def _doAsciiAnimationWrite(String, Function, Delay, Last=""):
        for Letter in String:
            Function(Last + Letter)
            time.sleep(Delay)
            Last = Last + Letter
        
    def _doAsciiAnimationClear(String, Function, Delay, Until=""):
        Last = String
        for Letter in String:
            Last = Last[:-1]
            Function(Last)
            time.sleep(Delay)

            if Last == Until:
                return
    
    def TitleAnimation():
        def Function(String):
            os.system(f"title {String}") # костыль
        
        Function(Locales.TitleAnimationFrame1)
        Animations._doAsciiAnimationWrite(Locales.TitleAnimationFrame2, Function, 0.025)
        time.sleep(0.5)
        Animations._doAsciiAnimationClear(Locales.TitleAnimationFrame2, Function, 0.025, "NoLove")
        time.sleep(0.3)
        Animations._doAsciiAnimationWrite(Locales.TitleAnimationFrame3, Function, 0.025, "NoLove")
    
    def LoadingAnimation():
        Animations._LoadingState = True

        Cycles = [                                                                                                             # https://github.com/0sir1ss/Anubis/blob/main/anubis.py :200
            "[   > >                                                                                           ]", 
            "[   > > > >                                                                                       ]", 
            "[   > > > > > >                                                                                   ]", 
            "[   > > > > > > > >                                                                               ]", 
            "[   > > > > > > > > > >                                                                           ]", 
            "[   > > > > > > > > > > > >                                                                       ]", 
            "[   > > > > > > > > > > > > > >                                                                   ]", 
            "[   > > > > > > > > > > > > > > > >                                                               ]", 
            "[   > > > > > > > > > > > > > > > > > >                                                           ]", 
            "[   > > > > > > > > > > > > > > > > > > > >                                                       ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > >                                                   ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > >                                               ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > >                                           ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > >                                       ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >                                   ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >                               ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >                           ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >                       ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >                   ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >               ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >           ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >       ]", 
            "[   > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > >   ]"
        ]

        Index = 0

        print("\n\n")
        while Animations._LoadingState:
            sys.stdout.write('\033[2K\033[1G')
            pystyle.Write.Print(pystyle.Center.XCenter(Cycles[Index]), Locales.Style, interval=0)
            Index += 1

            if Index == len(Cycles):
                Index = 0
            
            for Index in range(100):
                time.sleep(0.01)

                if not Animations._LoadingState:
                    break

        sys.stdout.write('\033[2K\033[1G')
        pystyle.Write.Print(pystyle.Center.XCenter(Cycles[len(Cycles)-1]), Locales.Style, interval=0)

class Protect:
    class Utils:
        def CreateSymbolTable(Source, NoJunk=False):
            JunkChance = 50
            JunkChanceInt = int(not NoJunk)

            SymbolTable = []
            for Symbol in Source:
                if Symbol not in SymbolTable or random.randint(1, JunkChance) == JunkChanceInt:
                    SymbolTable.append(Symbol)
            
            if not NoJunk:
                for Index in range(random.randint(1, 40)):
                    SymbolTable.append(random.choice(list("poiqweurytlkasdfghjmnbzxcvPOQIWUEYRTLKJASDHFGMNBZXCV1234567890")))

            return SymbolTable

        def IndentLevel(line):
            return len(line) - len(line.lstrip(" "))

        def SplitSource(source: str):
            Lines = []
            Parts = []

            for Line in source.split("\n"):
                if Line.replace(" ", "") != "":
                    Lines.append(Line + "\n")

            # print("- PRE SPLIT -")
            # for Line in Lines:
            #     print(Line)
            # print("- END PRE SPLIT -")

            Buffer = []

            def IndentLevel(line):
                return len(line) - len(line.lstrip(" "))

            for Index, Line in enumerate(Lines):
                CurrentIndent = IndentLevel(Line)
                NextIndent = IndentLevel(Lines[Index + 1]) if Index + 1 < len(Lines) else 0

                Buffer.append(Line)

                if CurrentIndent > 0 and NextIndent == 0 and not Lines[Index + 1].startswith("except") and not Lines[Index + 1].startswith("finally"):
                    # print("- PARSE -")
                    # print("Current index", Index)
                    # print("Next Index", Index+1)
                    # print("")
                    # print("Current indent", CurrentIndent)
                    # print("Next indent", NextIndent)
                    # print("")
                    # print("Current", Lines[Index])
                    # print("Next", Lines[Index+1])
                    Parts.append("\n".join(Buffer) + "\n")
                    Buffer = []
                elif CurrentIndent == 0 and NextIndent == 0:
                    Parts.append("\n".join(Buffer) + "\n")
                    Buffer = []

            if Buffer:
                Parts.append("\n".join(Buffer) + "\n")

            # print(Parts)
            return Parts
    
        def NewStringName(AlreadyUsedStrings=[]):
            while True:
                String = ""
                for Index in range(32):
                    String += random.choice(list("iIl1"))
                
                if String[0] in list("1234567890"):
                    String = "_" + String
                
                if String not in AlreadyUsedStrings:
                    break

            AlreadyUsedStrings.append(String)

            return String

    class Default:
        def ProtectInt(Int, Cycle=0):
            if (random.randint(1,3) == 1 or "0x" + str(Int) == str(hex(Int))) or Cycle > 2:
                Result = hex(Int)
            else:
                Int1 = random.randint(10**6, 10**9)

                if random.randint(1,2) == 1:
                    Result = hex(Int1) + "+" + Protect.Default.ProtectInt(Int - Int1, Cycle + 1)
                else:
                    Result = hex(Int + Int1) + "-" + Protect.Default.ProtectInt(Int1, Cycle + 1)

            return "(" + Result + ")"

        def ProtectString(String, ShouldReturnNothing=False):
                


            SymbolTable = list("__" + String + "__")
            SymbolTable.reverse()

            TableResult = '['

            for Symbol in SymbolTable:
                if random.randint(1,3) == 1 or Symbol in ["'", '"', "\n", "\\"]:
                    SymbolId = Protect.Default.ProtectInt(ord(Symbol))

                    TableResult += f"chr({SymbolId}),"
                else:
                    TableResult += f"'{Symbol}',"
            
            if TableResult.endswith(","):
                TableResult = TableResult[:-1]
            TableResult += "]"

            Result = f'"".join(list({TableResult}.__reversed__()))[{Protect.Default.ProtectInt(2)}:{Protect.Default.ProtectInt(-2)}]'

            if ShouldReturnNothing:
                RandomIndex = random.randint(0, len(TableResult)-1)
                Result = f'"".join(list({TableResult}.__reversed__()))[{Protect.Default.ProtectInt(RandomIndex)}:{Protect.Default.ProtectInt(RandomIndex)}]'

            return Result

        def CryptVariabales(Source): # Later
            return

        def MakeJunk(Type="Default", AlreadyUsedStrings=["NoLove"]): # Types: Default, FakeDecrypt, FakeString, RandomCall
            if Type == "Default":
                Type = random.randint(1,3)

                FirstSCount = random.randint(4,9)
                SecoundSCount = random.randint(4,9)

                AlreadyUsedStrings.append(Protect.Utils.NewStringName(AlreadyUsedStrings))
                
                if random.randint(1,2) == 1:
                    Library = random.choice(["os", "sys", "time", "io", "random"])
                    ObjectFromLibrary = random.choice(dir(__import__(Library)))
                    ArgumentsValue = random.randint(1,3)
                    Arguments = []

                    for Argument in range(ArgumentsValue):
                        ArgumentRandom = random.randint(1,3)
                        if ArgumentRandom == 1:
                            try:
                                Arguments.append(Protect.Default.ProtectString(random.choice(dir(__builtins__))))
                            except:
                                pass
                        elif ArgumentRandom == 2:
                            Arguments.append(Protect.Default.ProtectInt(random.randint(9999999999999, 9999999999999999999)))
                        elif ArgumentRandom == 3:
                            Arguments.append(random.choice(AlreadyUsedStrings))

                    SecondLine = f"__import__({Protect.Default.ProtectString(Library)}).__dict__[{Protect.Default.ProtectString(ObjectFromLibrary)}]({",".join(Arguments)})"
                else:
                    if random.randint(1,2) == 1:
                        SecondLine = f"{random.choice(AlreadyUsedStrings)}={Protect.Default.ProtectInt(random.randint(9999999999999, 9999999999999999999))}"
                    else:
                        SecondLine = f"{random.choice(AlreadyUsedStrings)}={random.choice(dir(__builtins__))}"

                return f"""if {"(" * FirstSCount}{Protect.Default.ProtectInt(random.randint(9999999999999, 9999999999999999999))}{")" * FirstSCount} == {"(" * SecoundSCount}{Protect.Default.ProtectInt(random.randint(9999999999999, 9999999999999999999))}{")" * SecoundSCount}:
 {SecondLine}"""
            elif Type == "FakeDecrypt":
                Type = random.randint(1,3)

                if Type == 1: # XOR
                    FunctionName = Protect.Utils.NewStringName(AlreadyUsedStrings)
                    ArgumentsValue = random.randint(1,5)
                    Arguments = []
        
                    for Argument in range(ArgumentsValue):
                        Arguments.append(Protect.Utils.NewStringName(AlreadyUsedStrings))

                    FirstString = Protect.Utils.NewStringName()
                    SecondString = Protect.Utils.NewStringName()
                    ThirdString = Protect.Utils.NewStringName()
                    FourthString = Protect.Utils.NewStringName()

                    return f"""def {FunctionName}({",".join(Arguments)}):
 {FirstString}=__import__({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("bytearray")}]()
 {SecondString}=__import__({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("len")}]({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=256)))})
 for {ThirdString},{FourthString} in __import__({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("enumerate")}]({random.choice(Arguments)}):
  {FirstString}.append({FourthString}^{random.choice(Arguments)}[{ThirdString}%{SecondString}])
 return __import__({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("bytes")}]({FirstString})
"""
                elif Type == 2: # Base64
                    FunctionName = Protect.Utils.NewStringName(AlreadyUsedStrings)
                    Argument = Protect.Utils.NewStringName(AlreadyUsedStrings)

                    return f"""def {FunctionName}({Argument}):
 return __import__({Protect.Default.ProtectString("base64")}).__dict__[{Protect.Default.ProtectString("b64decode")}]({Argument})"""
                elif Type == 3: # Hexlify
                    FunctionName = Protect.Utils.NewStringName(AlreadyUsedStrings)
                    Argument = Protect.Utils.NewStringName(AlreadyUsedStrings)

                    return f"""def {FunctionName}({Argument}):
 return __import__({Protect.Default.ProtectString("binascii")}).__dict__[{Protect.Default.ProtectString("hexlify")}]({Argument})"""
            elif Type == "FakeString":
                Type = random.randint(1,3)

                if Type == 1:
                    return f"{Protect.Utils.NewStringName(AlreadyUsedStrings)}={Protect.Default.ProtectInt(random.randint(9999999999999, 9999999999999999999))}"
                elif Type == 2:
                    return f"{Protect.Utils.NewStringName(AlreadyUsedStrings)}={Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=256)))}"
                elif Type == 3:
                    return f"{Protect.Utils.NewStringName(AlreadyUsedStrings)}={random.choice(dir(__builtins__))}"
            elif Type == "RandomCall": # Calling random object in used strings
                Type = random.randint(1,3)
                Source = ""

                if Type == 1:
                    Type = random.randint(1,4)
                    Source = f"while {Protect.Default.ProtectInt(0)}:"

                    if Type == 1:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}()"""
                    elif Type == 2:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))})"""
                    elif Type == 3:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}.append({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))})"""
                    elif Type == 4:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)} = {Protect.Default.ProtectInt(random.randint(1, 65535))}"""
                elif Type == 2:
                    Type = random.randint(1,4)
                    Source = f"if {Protect.Default.ProtectInt(random.randint(1, 123456))} == {Protect.Default.ProtectInt(random.randint(123457, 1234567890))}:"

                    if Type == 1:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}()"""
                    elif Type == 2:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))})"""
                    elif Type == 3:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}.append({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))})"""
                    elif Type == 4:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)} = {Protect.Default.ProtectInt(random.randint(1, 65535))}"""
                else:
                    Type = random.randint(1,4)
                    Source = f"def {Protect.Utils.NewStringName(AlreadyUsedStrings)}():"

                    if Type == 1:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}()"""
                    elif Type == 2:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))})"""
                    elif Type == 3:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)}.append({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))})"""
                    elif Type == 4:
                        return Source + f"""
 {random.choice(AlreadyUsedStrings)} = {Protect.Default.ProtectInt(random.randint(1, 65535))}"""
                
        def ReParse(Source):
            return ast.unparse(ast.parse(Source))

    def Protect(Source):
        AlreadyUsedStrings = []

        try:
            Source = Protect.Default.ReParse(Source)
        except:
            raise Exception("[NoLove] Failed to compile source")

        Mark1 = Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=256)))
        Mark2 = Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=256)))
        Mark3 = Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=256)))

        Mark1String = Protect.Utils.NewStringName(AlreadyUsedStrings)
        Mark2String = Protect.Utils.NewStringName(AlreadyUsedStrings)
        Mark3String = Protect.Utils.NewStringName(AlreadyUsedStrings)
        
        # First Layer

        File = open("AntiTamper\\Main.py", "r") # Applying main AntiTamper
        AntiTamper = File.read()
        File.close()

        Parts = Protect.Utils.SplitSource(AntiTamper + "\n" + Source)

        Parts.insert(0, f'{Mark1String}={Mark1}\nif globals().get("this_file_was_protected_by_nolove") == None or this_file_was_protected_by_nolove != "https://github.com/Luashers" or _ != "https://github.com/Luashers":\n __import__("os")._exit(0)\nif {Mark1String} != {Mark1}:\n __import__("os")._exit()\n') # Watermark & Mark1 check

        for Index in range(random.randint(30, 50)): # junk count
            JunkType = random.choice(["Default", "FakeDecrypt", "FakeString", "RandomCall"])

            Parts.insert(random.randint(1, len(Parts)), Protect.Default.MakeJunk(JunkType, AlreadyUsedStrings) + "\n")

            if random.randint(1,2) == 2:
                Parts.insert(0, " " * random.randint(1, 37) + "\n")
        
        Parts.insert(len(Parts), "__import__('os')._exit(0)")

        def AddJunk(): # Adding junk with 50% chance
            if random.randint(1,18) == 1:
                return Protect.Default.MakeJunk(random.choice(["Default", "FakeDecrypt", "FakeString", "RandomCall"]), AlreadyUsedStrings) + "\n" # Creating new junk
            
            return ""

        Import = Protect.Utils.NewStringName(AlreadyUsedStrings)

        Source = f"""
{AddJunk()}{AddJunk()}{AddJunk()}
{Import} = __builtins__.__dict__[{Protect.Default.ProtectString("__import__")}]
"""
        
        RealPartTable = {}
        FakePartTable = {}
        for PartIndex, Part in enumerate(Parts):
            Type = random.randint(1,2)

            Source += f"{AddJunk()}" # Junk

            if Type == 1: # Define
                RealPartTable[PartIndex] = [Protect.Utils.NewStringName(AlreadyUsedStrings), "def"]
                Source += f"""def {RealPartTable[PartIndex][0]}():
 return {Protect.Default.ProtectString(Part)}\n"""
            elif Type == 2: # Same but with arg
                RealPartTable[PartIndex] = [Protect.Utils.NewStringName(AlreadyUsedStrings), "def_args"]
                Source += f"""def {RealPartTable[PartIndex][0]}({Protect.Utils.NewStringName(AlreadyUsedStrings)}):
 return {Protect.Default.ProtectString(Part)}\n"""
            
            Source += f"{AddJunk()}" # Junk

            if random.randint(1,2) == 2: # Fake parts
                Type = random.randint(1,2)
                if Type == 1: # Fake Define
                    Table = Protect.Utils.CreateSymbolTable(random.choices(Parts), NoJunk=True)
                    random.shuffle(Table)

                    FakePartTable[PartIndex] = [Protect.Utils.NewStringName(AlreadyUsedStrings), "def_fake"]
                    Source += f"""def {FakePartTable[PartIndex][0]}():
 return {Protect.Default.ProtectString("".join(Table), ShouldReturnNothing=True)}\n"""
                elif Type == 2: # Fake Define but with arg
                    Table = Protect.Utils.CreateSymbolTable(random.choices(Parts), NoJunk=True)
                    random.shuffle(Table)

                    FakePartTable[PartIndex] = [Protect.Utils.NewStringName(AlreadyUsedStrings), "def_args_fake"]
                    Source += f"""def {FakePartTable[PartIndex][0]}({Protect.Utils.NewStringName(AlreadyUsedStrings)}):
 return {Protect.Default.ProtectString("".join(Table), ShouldReturnNothing=True)}\n"""
            
            Source += f"{AddJunk()}" # Junk
            
            if random.randint(1,3) == 3 and FakePartTable != {}: # Fake call
                RandomPart = FakePartTable[random.choice(list(FakePartTable))]
                RandomInt = random.randint(1, 1234567890)

                if RandomPart[1] in ["def_args_fake"]:
                    Source += f"""if {Protect.Default.ProtectInt(RandomInt)} == {Protect.Default.ProtectInt(RandomInt)}:
 {Import}({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("exec")}]({RandomPart[0]}({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))}))\n"""
                elif RandomPart[1] in ["def_fake"]:
                    Source += f"""if {Protect.Default.ProtectInt(RandomInt)} == {Protect.Default.ProtectInt(RandomInt)}:
 {Import}({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("exec")}]({RandomPart[0]}())\n"""
            
            Source += f"{AddJunk()}" # Junk

            # print(PartTable)
            # print("=" * 50)
            # print(" Part Table End")
            # print("=" * 50)
            Part = RealPartTable[PartIndex]
            RandomInt = random.randint(1, 1234567890)

            if Part[1] == "def_args":
                Source += f"""if {Protect.Default.ProtectInt(RandomInt)} == {Protect.Default.ProtectInt(RandomInt)}:
 {Import}({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("exec")}]({Part[0]}({Protect.Default.ProtectString("".join(random.choices(list("POIQWUEYRTLKJASHDFGNMBZXCVpoiqwueyrtlkjashdfgmnbzxcv_"), k=16)))}))\n"""
            elif Part[1] == "def":
                Source += f"""if {Protect.Default.ProtectInt(RandomInt)} == {Protect.Default.ProtectInt(RandomInt)}:
 {Import}({Protect.Default.ProtectString("builtins")}).__dict__[{Protect.Default.ProtectString("exec")}]({Part[0]}())\n"""
            
            Source += f"{AddJunk()}" # Junk

            if random.randint(1,2) == 2: # Renaming import var/making fake rename
                if random.randint(1,2) == 2: # Real
                    NewImport = Protect.Utils.NewStringName(AlreadyUsedStrings)
                    Source += f"{NewImport} = {Import}\n"
                    Import = NewImport
                else: # Fake
                    FakeImport = Protect.Utils.NewStringName(AlreadyUsedStrings)
                    Source += f"{FakeImport} = {Import}\n"
            
            
            Source += f"{AddJunk()}" # Junk

        # Final Layer

        Source = f"""
_, this_file_was_protected_by_nolove, _ = ["https://github.com/Luashers"]                                                                                                             *{Protect.Default.ProtectInt(3)}

__import__({Protect.Default.ProtectString("os")}).__dict__[{Protect.Default.ProtectString("__builtins__")}][{Protect.Default.ProtectString("exec")}](__import__({Protect.Default.ProtectString("zlib")}).__dict__[{Protect.Default.ProtectString("decompress")}](__import__({Protect.Default.ProtectString("base64")}).__dict__[{Protect.Default.ProtectString("b64decode")}](b'{base64.b64encode(zlib.compress(Source.encode())).decode()}')))"""

        return Source

threading.Thread(target=Animations.TitleAnimation).start()

pystyle.Write.Print(pystyle.Center.XCenter(Locales.Logo) + "\n\n", Locales.Style, interval = 0.0005)

while True:
    FilePath = pystyle.Write.Input(f"[?] {Locales.SelectAnFile} -> ", Locales.Style, interval = 0.001).replace('"', '')

    if not os.path.exists(FilePath):
        pystyle.Write.Print(f"[!] {Locales.FileNotFound}.\n", Locales.Style, interval = 0.0005)
    elif not FilePath.endswith(".py") and not FilePath.endswith(".pyw"):
        pystyle.Write.Print(f"[!] {Locales.InvalidExtension}.\n", Locales.Style, interval = 0.0005)
    else:
        break

try:
    File = open(FilePath, "rb")
    Source = File.read()
    File.close()
except:
    pystyle.Write.Print(f"[!] {Locales.FailedToReadFile}.\n", Locales.Style, interval = 0.0005)
    os._exit(1)

pystyle.Write.Print(f"[+] {Locales.ObfuscationStart}.\n", Locales.Style, interval = 0.0005)

threading.Thread(target=Animations.LoadingAnimation).start()

Result = Protect.Protect(Source)

Animations._LoadingState = False

time.sleep(0.5)

pystyle.Write.Print(f"\n\n[+] {Locales.ObfuscationSuccessfull}.\n", Locales.Style, interval = 0.0005)

OutFile = "".join(FilePath.split("\\")[-1:]).split(".")[0] + f"-obfuscated-{random.randint(1000,9999)}.py"
try:
    File = open(OutFile, "w")
    File.write(Result)
    File.close()
except:
    pystyle.Write.Print(f"[+] {Locales.UnableToWrite}.\n", Locales.Style, interval = 0.0005)
    os._exit(1)

pystyle.Write.Print(f"[+] {Locales.FileSavedAs} {OutFile}.\n", Locales.Style, interval = 0.0005)

os.system("pause>nul")