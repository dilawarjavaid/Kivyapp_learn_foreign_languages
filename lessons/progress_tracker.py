"""
Progress tracking for language learning
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class ProgressTracker:
    def __init__(self, progress_file: str = "data/progress.json"):
        self.progress_file = progress_file
        self.progress_data = self.load_progress()
    
    def load_progress(self) -> Dict:
        """Load progress data from file"""
        try:
            if os.path.exists(self.progress_file):
                with open(self.progress_file, 'r', encoding='utf-8') as f:
                    return json.load(f)

else:

return {
                    "user_stats": {
                        "total_phrases_learned": 0,
                        "total_practice_sessions": 0,
                        "current_streak": 0,
                        "longest_streak": 0,
                        "last_practice_date": None
                    },
                    "phrase_progress": {},  # phrase_id: {attempts, correct, last_practiced}
                    "category_progress": {}  # category: {completed, total, mastery_level}
                }

except Exception as e:
            print(f"Error loading progress: {e}")
            return {
                "user_stats": {
                    "total_phrases_learned": 0,
                    "total_practice_sessions": 0,
                    "current_streak": 0,
                    "longest_streak": 0,
                    "last_practice_date": None
                },
                "phrase_progress": {},
                "category_progress": {}
            }
    
    def save_progress(self):
        """Save progress data to file"""
        try:
os.makedirs(os.path.dirname(self.progress_file), exist_ok=True)
            with open(self.progress_file, 'w', encoding='utf-8') as f:
                json.dump(self.progress_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving progress: {e}")
    
    def record_flashcard_practice(self, phrase_id: str, correct: bool):
        """Record flashcard practice result"""
        if phrase_id not in self.progress_data["phrase_progress"]:
            self.progress_data["phrase_progress"][phrase_id] = {
                "attempts": 0,
                "correct": 0,
                "last_practiced": None,
                "mastery_level": 0  # 0-5 scale
            }

phrase_progress = self.progress_data["phrase_progress"][phrase_id]
        phrase_progress["attempts"] += 1
        if correct:
            phrase_progress["correct"] += 1
        
        phrase_progress["last_practiced"] = datetime.now().isoformat()
 if phrase_progress["attempts"] > 0:
            accuracy = phrase_progress["correct"] / phrase_progress["attempts"]
            if accuracy >= 0.9:
                phrase_progress["mastery_level"] = 5
            elif accuracy >= 0.8:
                phrase_progress["mastery_level"] = 4
            elif accuracy >= 0.7:
                phrase_progress["mastery_level"] = 3
            elif accuracy >= 0.5:
                phrase_progress["mastery_level"] = 2
            else:
                phrase_progress["mastery_level"] = 1

 self.save_progress()
    
    def record_typing_practice(self, phrase_id: str, correct: bool):
        """Record typing practice result"""

 self.record_flashcard_practice(phrase_id, correct)
    
    def update_user_stats(self, session_completed: bool = True):
        """Update overall user statistics"""
        user_stats = self.progress_data["user_stats"]
        
        if session_completed:
            user_stats["total_practice_sessions"] += 1

 today = datetime.now().date()
            if user_stats["last_practice_date"]:
                last_practice = datetime.fromisoformat(user_stats["last_practice_date"]).date()
                if (today - last_practice).days == 1:
                    user_stats["current_streak"] += 1
                    if user_stats["current_streak"] > user_stats["longest_streak"]:
                        user_stats["longest_streak"] = user_stats["current_streak"]
                elif (today - last_practice).days > 1:
                    user_stats["current_streak"] = 1  # Reset streak
            else:
                user_stats["current_streak"] = 1
            
            user_stats["last_practice_date"] = datetime.now().isoformat()
        
        self.save_progress()

def get_phrase_mastery(self, phrase_id: str) -> int:
        """Get mastery level for a specific phrase (0-5)"""
        if phrase_id in self.progress_data["phrase_progress"]:
            return self.progress_data["phrase_progress"][phrase_id]["mastery_level"]
        return 0
    
    def get_category_progress(self, category: str) -> Dict:
        """Get progress for a specific category"""
        return self.progress_data["category_progress"].get(category, {
            "completed": 0,
            "total": 0,
            "mastery_level": 0
        })
    
    def get_user_stats(self) -> Dict:
        """Get overall user statistics"""
        return self.progress_data[“user_stats"]

def get_weak_phrases(self, limit: int = 10) -> List[str]:
        """Get phrases that need more practice"""
        weak_phrases = []
        for phrase_id, progress in self.progress_data["phrase_progress"].items():
            if progress["attempts"] > 0:
                accuracy = progress["correct"] / progress["attempts"]
                if accuracy < 0.7:  # Below 70% accuracy
                    weak_phrases.append((phrase_id, accuracy))

weak_phrases.sort(key=lambda x: x[1])
        return [phrase_id for phrase_id, _ in weak_phrases[:limit]]
    
    def generate_phrase_id(self, english_text: str, category: str) -> str:
        """Generate a unique phrase ID"""

        return f"{category}_{hash(english_text) % 10000}"
if __name__ == "__main__":
    tracker = ProgressTracker()
    print("Progress tracker initialized!")
    print("User stats:", tracker.get_user_stats())
