"""
Isaan Language Learning Screens Module
"""

from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.metrics import dp

class MainMenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'main_menu'
        self.setup_ui()
    
    def setup_ui(self):
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))

title = Label(
            text='🎯 Isaan Language Learning',
            font_size=dp(22),
            size_hint_y=None,
            height=dp(60),
            bold=True
        )
        layout.add_widget(title)

  welcome = Label(
            text='Welcome to your Isaan Language App!\n\n'
                 'This app will help you learn Isaan/Thai phrases.',
            font_size=dp(16),
            halign='center',
            valign='middle'
        )
        layout.add_widget(welcome)

features = [
            ("🗣️ Conversation Practice", self.dummy_action),
            ("🃏 Flashcards", self.dummy_action),
            ("📝 Quiz Mode", self.dummy_action),
            ("📚 Lessons", self.dummy_action),
            ("📊 Progress", self.dummy_action),
        ]
        
        for text, callback in features:
            btn = Button(
                text=text,
                size_hint_y=None,
                height=dp(65),
                font_size=dp(17)
            )
            btn.bind(on_press=callback)
            layout.add_widget(btn)

 exit_btn = Button(
            text='🚪 Exit',
            size_hint_y=None,
            height=dp(60),
            background_color=(0.8, 0.2, 0.2, 1),
            color=(1, 1, 1, 1),
            font_size=dp(18),
            bold=True
        )
        exit_btn.bind(on_press=self.exit_app)
        layout.add_widget(exit_btn)
        
        self.add_widget(layout)
    
    def dummy_action(self, instance):
        from kivy.uix.popup import Popup
        content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))
        
        message = Label(
            text='This feature is coming soon!',
            font_size=dp(16),
            halign='center'
        )
        content.add_widget(message)
        
        close_btn = Button(
            text='Close',
            size_hint_y=None,
            height=dp(50)
        )
        
        popup = Popup(
            title='Coming Soon',
            content=content,
            size_hint=(0.8, 0.6)
        )
        
        close_btn.bind(on_press=popup.dismiss)
        content.add_widget(close_btn)
        popup.open()
    
    def exit_app(self, instance):
        from kivy.app import App
        App.get_running_app().stop()

class IsaanScreens:
    def __init__(self):
        self.screens = {}
        
    def add_screen(self, screen_name, screen_class):
        """Add a screen to the screen manager"""
        self.screens[screen_name] = screen_class
        
    def get_screens(self):
        """Get all screens"""
        return self.screens
