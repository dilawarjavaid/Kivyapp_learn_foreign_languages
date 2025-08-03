"""
Isaan Language Learning App - Mobile Version
With custom lessons and screens from Mac app
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import your custom modules
try:
    from lessons.lesson_manager import LessonManager
    from lessons.flashcards import FlashcardSystem
    from lessons.quiz_mode import QuizMode
    from lessons.conversation_mode import ConversationMode
    from lessons.progress_tracker import ProgressTracker
    HAS_CUSTOM_MODULES = True
    print("✅ Custom modules imported successfully!")
except ImportError as e:
    print(f"⚠️  Could not import custom modules: {e}")
    HAS_CUSTOM_MODULES = False

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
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
        
        # Title
        title = Label(
            text='🎯 Isaan Language Learning',
            font_size=dp(22),
            size_hint_y=None,
            height=dp(60),
            bold=True
        )
        layout.add_widget(title)
        
        # Status message
        if HAS_CUSTOM_MODULES:
            status = Label(
                text='✅ Custom modules loaded!\nReady to learn Isaan/Thai!',
                font_size=dp(16),
                size_hint_y=None,
                height=dp(60)
            )
        else:
            status = Label(
                text='⚠️ Using basic features\nCustom modules not available',
                font_size=dp(16),
                size_hint_y=None,
                height=dp(60),
                color=(0.8, 0.6, 0.2, 1)
            )
        layout.add_widget(status)
        
        # Feature buttons
        features = [
            ("🗣️ Conversation Practice", self.go_conversation),
            ("🃏 Flashcards", self.go_flashcards),
            ("📝 Quiz Mode", self.go_quiz),
            ("📚 Lessons", self.go_lessons),
            ("📊 Progress", self.go_progress),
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
        
        # Settings and Exit
        bottom_layout = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))
        
        settings_btn = Button(
            text='⚙️ Settings',
            size_hint_x=0.4
        )
        settings_btn.bind(on_press=self.go_settings)
        bottom_layout.add_widget(settings_btn)
        
        exit_btn = Button(
            text='🚪 Exit',
            size_hint_x=0.6,
            background_color=(0.8, 0.2, 0.2, 1)
        )
        exit_btn.bind(on_press=self.exit_app)
        bottom_layout.add_widget(exit_btn)
        
        layout.add_widget(bottom_layout)
        self.add_widget(layout)
    
    def go_conversation(self, instance):
        self.show_feature("🗣️ Conversation Practice", "Practice conversations with AI tutor!")
    
    def go_flashcards(self, instance):
        self.show_feature("🃏 Flashcards", "Study vocabulary with flashcards!")
    
    def go_quiz(self, instance):
        self.show_feature("📝 Quiz Mode", "Test your knowledge with quizzes!")
    
    def go_lessons(self, instance):
        self.show_feature("📚 Lessons", "Browse structured lessons!")
    
    def go_progress(self, instance):
        self.show_feature("📊 Progress", "Track your learning progress!")
    
    def go_settings(self, instance):
        self.show_feature("⚙️ Settings", "Configure app settings!")
    
    def show_feature(self, title, content):
        from kivy.uix.popup import Popup
        popup_content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))
        
        message = Label(
            text=content,
            font_size=dp(16),
            halign='center'
        )
        popup_content.add_widget(message)
        
        close_btn = Button(
            text='Close',
            size_hint_y=None,
            height=dp(50)
        )
        
        popup = Popup(
            title=title,
            content=popup_content,
            size_hint=(0.8, 0.6)
        )
        
        close_btn.bind(on_press=popup.dismiss)
        popup_content.add_widget(close_btn)
        popup.open()
    
    def exit_app(self, instance):
        App.get_running_app().stop()

class IsaanMobileApp(App):
    def build(self):
        self.title = 'Isaan Language Learning'
        sm = ScreenManager()
        sm.add_widget(MainMenuScreen())
        return sm

if __name__ == '__main__':
    IsaanMobileApp().run()
