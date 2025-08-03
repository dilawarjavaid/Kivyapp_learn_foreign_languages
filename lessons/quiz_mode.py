"""
Quiz mode for language learning
"""

import random
from typing import List, Dict, Tuple
from lessons.lesson_manager import LessonManager

class QuizMode:
    def __init__(self):
        self.lesson_manager = LessonManager()
        self.current_quiz = []
        self.current_question = 0
        self.score = 0
        self.total_questions = 0
    
    def generate_multiple_choice_quiz(self, category: str, num_questions: int = 10) -> List[Dict]:
        """Generate a multiple choice quiz"""
        lesson_data = self.lesson_manager.get_lessons_by_category(category)
        if not lesson_data or not lesson_data.get('phrases'):
            return []
        
        phrases = lesson_data['phrases']
        if len(phrases) < 4:

num_questions = min(num_questions, len(phrases))
        
        quiz_questions = []

selected_phrases = random.sample(phrases, min(num_questions, len(phrases)))
        
        for phrase in selected_phrases:

question = {
                "question_type": "translation",
                "english": phrase['english'],
                "correct_answer": phrase['thai_script'],
                "choices": [],
                "romanization": phrase.get('romanization', ''),
                "example_usage": phrase.get('example_usage', '')
            }

other_phrases = [p for p in phrases if p['english'] != phrase['english']]
            wrong_choices = random.sample(other_phrases, min(3, len(other_phrases)))
            

all_choices = [phrase['thai_script']] + [p['thai_script'] for p in wrong_choices]
            random.shuffle(all_choices)
            question['choices'] = all_choices
            
            quiz_questions.append(question)
        
        return quiz_questions
    
    def generate_reverse_quiz(self, category: str, num_questions: int = 10) -> List[Dict]:
        """Generate a reverse quiz (Thai to English)"""
        lesson_data = self.lesson_manager.get_lessons_by_category(category)
        if not lesson_data or not lesson_data.get('phrases'):
            return []
        
        phrases = lesson_data['phrases']
        quiz_questions = []

selected_phrases = random.sample(phrases, min(num_questions, len(phrases)))
        
        for phrase in selected_phrases:

question = {
                "question_type": "reverse_translation",
                "thai_script": phrase['thai_script'],
                "correct_answer": phrase['english'],
                "choices": [],
                "romanization": phrase.get('romanization', ''),
                "example_usage": phrase.get('example_usage', '')
            }

other_phrases = [p for p in phrases if p['english'] != phrase['english']]
            wrong_choices = random.sample(other_phrases, min(3, len(other_phrases)))
all_choices = [phrase['english']] + [p['english'] for p in wrong_choices]
            random.shuffle(all_choices)
            question['choices'] = all_choices
            
            quiz_questions.append(question)
        
        return quiz_questions
    
    def generate_mixed_quiz(self, category: str, num_questions: int = 10) -> List[Dict]:
        """Generate a mixed quiz (both directions)"""

half_questions = num_questions // 2
        
        translation_quiz = self.generate_multiple_choice_quiz(category, half_questions)
        reverse_quiz = self.generate_reverse_quiz(category, num_questions - half_questions)

mixed_quiz = translation_quiz + reverse_quiz
        random.shuffle(mixed_quiz)
        
        return mixed_quiz
    
    def check_answer(self, question: Dict, user_choice: int) -> Tuple[bool, str]:
        """Check if user's answer is correct"""
        if 0 <= user_choice < len(question['choices']):
            selected_answer = question['choices'][user_choice]
            is_correct = selected_answer == question['correct_answer']
            
            if is_correct:
                feedback = "✅ Correct!"
            else:
                feedback = f"❌ Incorrect. The correct answer is: {question['correct_answer']}"
            
            return is_correct, feedback
        
        return False, "Invalid choice"
    
    def get_quiz_stats(self) -> Dict:
        """Get current quiz statistics"""
        if self.total_questions > 0:
            percentage = (self.score / self.total_questions) * 100
        else:
            percentage = 0
            
        return {
            "
"score": self.score,
            "total": self.total_questions,
            "percentage": percentage
        }

if __name__ == "__main__":
    quiz = QuizMode()
    print("Quiz mode initialized!")
