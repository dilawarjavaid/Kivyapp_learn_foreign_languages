"""
Simple Isaan Language Learning App
"""

from kivy.app import App
from kivy.uix.label import Label

class IsaanLanguageApp(App):
    def build(self):
        return Label(text='สวัสดี! Hello Isaan Language App!')

if __name__ == '__main__':
    IsaanLanguageApp().run()
