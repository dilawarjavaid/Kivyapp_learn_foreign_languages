"""
Lesson Manager for Isaan Language Learning App
"""

import json
import os
from typing import List, Dict, Optional

class LessonManager:
    def __init__(self, data_file: str = "data/lessons.json"):
        self.data_file = data_file
        self.lessons = self.load_lessons()
        
    def load_lessons(self) -> Dict:
        """Load lessons from JSON file"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Lessons file {self.data_file} not found")
            return {}
        except json.JSONDecodeError as e:
            print(f"Error loading lessons: {e}")
            return {}
    
    def get_categories(self) -> List[str]:
        """Get all available categories"""
        return list(self.lessons.keys())
    
    def get_lessons_by_category(self, category: str) -> Optional[Dict]:
        """Get all lessons for a specific category"""
        return self.lessons.get(category)
    
    def get_lessons_by_difficulty(self, difficulty: str) -> List[Dict]:
        """Get lessons filtered by difficulty level"""
        filtered_lessons = []
        for category, lesson_data in self.lessons.items():
            if lesson_data.get('difficulty') == difficulty:
                filtered_lessons.append(lesson_data)
        return filtered_lessons
    
    def get_random_phrase(self, category: str = None) -> Optional[Dict]:
        """Get a random phrase, optionally from a specific category"""
        import random
        if category:
            lesson = self.lessons.get(category)
            if lesson and lesson.get('phrases'):
                return random.choice(lesson['phrases'])
        else:

all_phrases = []
            for lesson_data in self.lessons.values():
                all_phrases.extend(lesson_data.get('phrases', []))
            if all_phrases:
                return random.choice(all_phrases)
        return None
    
    def get_phrase_by_english(self, english_text: str) -> Optional[Dict]:
        """Find a phrase by its English text"""
        for lesson_data in self.lessons.values():
            for phrase in lesson_data.get('phrases', []):
                if phrase.get('english', '').lower() == english_text.lower():
                    return phrase
        return None
    
    def get_phrase_by_id(self, phrase_id: str) -> Optional[Dict]:
        """Find a phrase by its ID"""

Simple implementation - in practice, you might store IDs in the JSON
        for lesson_data in self.lessons.values():
            for phrase in lesson_data.get('phrases', []):
                # Generate ID on the fly for matching
                generated_id = f"{lesson_data['category']}_{hash(phrase.get('english', '')) % 10000}"
                if generated_id == phrase_id:
                    return phrase
        return None

if __name__ == "__main__":
    lm = LessonManager()
    print("Lesson manager initialized!")
