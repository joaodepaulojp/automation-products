import pyautogui
import pandas as pd
import time

#import database produtos.csv
table = pd.read_csv("produtos.csv")
# print(table)

#sets the command wait time
pyautogui.PAUSE = 0.5

#system open
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

#loading
time.sleep(2)

#system login
pyautogui.click(x=726, y=365)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.click(x=956, y=531)

#close password box
time.sleep(2)
pyautogui.click(x=1140, y=358)

#products register
for line in table.index:
    pyautogui.click(x=749, y=247)
    pyautogui.write(str(table.loc[line, "codigo"]))
    pyautogui.press("tab")
    pyautogui.write(str(table.loc[line, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(table.loc[line, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(table.loc[line, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(table.loc[line, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(table.loc[line, "custo"]))
    pyautogui.press("tab")
    if not pd.isna(table.loc[line, "obs"]):
        pyautogui.write(str(table.loc[line, "obs"]))
    
    pyautogui.click(x=871, y=907)
    pyautogui.scroll(5000)

