import os
import sys

# Desativa logs do Kivy no console para limpeza visual
os.environ['KIVY_NO_CONSOLELOG'] = '1'

# Tenta carregar bibliotecas Android. Se não conseguir, assume modo Windows.
try:
    from kivy.app import App
    from kivy.uix.button import Button
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.label import Label
    from jnius import autoclass
    SHIZUKU_DISPONIVEL = True
except ImportError:
    SHIZUKU_DISPONIVEL = False
    
    # Classes Mock para rodar no Windows sem quebrar
    class App:
        def run(self): print("Simulação rodando no Windows")
    class Button:
        def __init__(self, **kwargs): pass
        def bind(self, **kwargs): pass
    class BoxLayout:
        def __init__(self, **kwargs): pass
        def add_widget(self, widget): pass
    class Label:
        def __init__(self, **kwargs): pass
    def autoclass(name): return None

# Classe principal
class AppLimpezaCache(App):
    def build(self):
        print("Buildando interface...")
        return None

if __name__ == '__main__':
    AppLimpezaCache().run()