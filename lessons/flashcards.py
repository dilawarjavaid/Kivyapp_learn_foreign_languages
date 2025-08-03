"""
Flashcard system for language learning
"""

import random
from typing import List, Dict, Optional
from lessons.lesson_manager import LessonManager

class FlashcardSystem:
    def __init__(self):
        self.lesson_manager = LessonManager()
        self.current_cards = []
        self.current_index = 0
        self.showing_answer = False
        
    def load_cards(self, category: str = None, difficulty: str = None):
        """Load flashcards for practice"""
        self.current_cards = []
        
        if category:
            lesson = self.lesson_manager.get_lessons_by_category(category)
            if lesson:
                self.current_cards = lesson.get('phrases', [])
        elif difficulty:
            lessons = self.lesson_manager.get_lessons_by_difficulty(difficulty)
            for lesson in lessons:
                self.current_cards.extend(lesson.get('phrases', []))
        else:

for lesson_data in self.lesson_manager.lessons.values():
                self.current_cards.extend(lesson_data.get('phrases', []))
        
        self.shuffle_cards()
        self.current_index = 0
        self.showing_answer = False
    
    def shuffle_cards(self):
        """Shuffle the current cards"""
        random.shuffle(self.current_cards)
    
    def get_current_card(self) -> Optional[Dict]:
        """Get the current flashcard"""
        if 0 <= self.current_index < len(self.current_cards):
            return self.current_cards[self.current_index]
        return None
    
    def next_card(self) -> bool:
        """Move to next card, return True if successful"""
        if self.current_index < len(self.current_cards) - 1:
            self.current_index += 1
            self.showing_answer = False
            return True
        return False
    
    def previous_card(self) -> bool:
        """Move to previous card, return True if successful"""
        if self.current_index > 0:
            self.current_index -= 1
            self.showing_answer = False
            return True
        return False
    
    def flip_card(self):
        """Flip the card to show/hide answer"""
        self.showing_answer = not self.showing_answer
    
    def get_progress(self) -> Dict:
        """Get current progress information"""
        total = len(self.current_cards)
        current = self.current_index + 1 if total > 0 else 0
        return {
            "current": current,
            "total": total,
            "percentage": (current / total * 100) if total > 0 else 0
        }

if __name__ == "__main__":
    fc = FlashcardSystem()
    print("Flashcard system initialized!")
