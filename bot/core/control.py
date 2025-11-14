import time
from pyautogui import keyDown,keyUp

print('Vamos a testear el control y verificar que las teclas precionadas interacutan con el emulador')


def Press_A():
    keyDown('l')
    time.sleep(0.2)
    keyUp('l')

def Press_B():
    keyDown('k')
    time.sleep(0.2)
    keyUp('k')

def Press_Start():
    keyDown('e')
    time.sleep(0.2)
    keyUp('e')

def Press_Select():
    keyDown('r')
    time.sleep(0.2)
    keyUp('r')

def Press_Arriba():
    keyDown('w')
    time.sleep(0.2)
    keyUp('w')

def Press_Abajo():
    keyDown('s')
    time.sleep(0.2)
    keyUp('s')

def Press_Izquierda():
    keyDown('a')
    time.sleep(0.2)
    keyUp('a')

def Press_Derecha():
    keyDown('d')
    time.sleep(0.2)
    keyUp('d')


def SoftReset():
    print("Ejecutando Soft Reset (A + B + Start + Select)...")
    
    keyDown('l')  
    keyDown('k')  
    keyDown('e')  
    keyDown('r')  
    
    time.sleep(0.2)  # 200ms suele ser suficiente
    
    # Soltar todas las teclas
    keyUp('r')  
    keyUp('e')  
    keyUp('k')  
    keyUp('l')  
    
    print("Soft Reset completado!")