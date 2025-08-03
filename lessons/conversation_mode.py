"""
Conversation mode for language learning
"""

import random
from typing import List, Dict, Tuple
from lessons.lesson_manager import LessonManager

class ConversationMode:
    def __init__(self):
        self.lesson_manager = LessonManager()
        self.conversation_history = []
        self.current_scenario = None
        self.scenarios = self._load_scenarios()
    
    def _load_scenarios(self) -> Dict:
        """Load conversation scenarios"""

 return {
            "greetings": {
                "title": "Greetings and Introductions",
                "description": "Practice basic greetings and meeting people",
                "dialogue": [
                    {
 "speaker": "native",
                        "text": "สวัสดีครับ",
                        "english": "Hello",
                        "responses": [
                            {"text": "Hello!", "thai": "สวัสดี", "points": 10},
                            {"text": "Hi, how are you?", "thai": "สวัสดี คุณสบายดีไหม", "points": 15},
                            {"text": "Nice to meet you", "thai": "ยินดีที่ได้รู้จัก", "points": 15}
                        ]
                    },
                    {
                        "speaker": "native",
                        "text": "คุณชื่ออะไรครับ",
                        "english": "What's your name?",
                        "responses": [
{"text": "My name is [your name]", "thai": "ผมชื่อ...", "points": 10},
                            {"text": "I'm [your name]", "thai": "ผมชื่อ...", "points": 10},
                            {"text": "Nice to meet you, I'm [name]", "thai": "ยินดีที่ได้รู้จัก ผมชื่อ...", "points": 20}
                        ]
                    }
                ]
            },
            "shopping": {
                "title": "Shopping Conversation",
                "description": "Practice buying items and asking prices",
                "dialogue": [
                    {
                        "speaker": "shopkeeper",
                        "text": "สวัสดีค่ะ ต้องการอะไรไหม",
                        "english": "Hello, do you need anything?",
                        "responses": [
{"text": "Yes, I want apples", "thai": "ใช่ ผมอยากได้แอปเปิ้ล", "points": 15},
                            {"text": "How much is this?", "thai": "นี่ราคาเท่าไหร่", "points": 15},
                            {"text": "Do you have red apples?", "thai": "คุณมีแอปเปิ้ลสีแดงไหม", "points": 20}
                        ]
                    }
                ]
            },
            "travel": {
                "title": "Travel Directions",
                "description": "Ask for directions and travel information",
                "dialogue": [
                    {
                        "speaker": "local",
                        "text": "สวัสดี ไปสกลนครยังไง",
                        "english": "Hello, how do I get to Sakon Nakhon?",
                        "responses": [
{"text": "Go straight and turn left", "thai": "ไปตรงแล้วเลี้ยวซ้าย", "points": 15},
                            {"text": "It's far, you need a bus", "thai": "ไกลมาก คุณต้องนั่งรถเมล์", "points": 20},
                            {"text": "Sorry, I don't know", "thai": "ขอโทษ ผมไม่ทราบ", "points": 10}
                        ]
                    }
                ]
            }
        }
    
    def get_available_scenarios(self) -> List[str]:
        """Get list of available conversation scenarios"""
        return list(self.scenarios.keys())
    
    def get_scenario_info(self, scenario_key: str) -> Dict:
        """Get information about a specific scenario"""
        return self.scenarios.get(scenario_key, {})
    
    def start_conversation(self, scenario_key: str) -> Dict:
        """Start a conversation scenario"""
        if scenario_key not in self.scenarios:
            return None

self.current_scenario = scenario_key
        self.conversation_history = []
        
        scenario = self.scenarios[scenario_key]
        return {
            "title": scenario["title"],
            "description": scenario["description"],
            "first_turn": scenario["dialogue"][0] if scenario["dialogue"] else None
        }
    
    def get_next_turn(self, user_response_index: int = None, current_turn_index: int = 0) -> Dict:
        """Get the next turn in conversation"""
        if not self.current_scenario:
            return None
        
        scenario = self.scenarios[self.current_scenario]
        dialogue = scenario.get("dialogue", [])
        
        if current_turn_index < len(dialogue):
            return dialogue[current_turn_index]

  return None
    
    def generate_practice_dialogue(self, category: str) -> List[Dict]:
        """Generate a practice dialogue from existing phrases"""
        lesson_data = self.lesson_manager.get_lessons_by_category(category)
        if not lesson_data or not lesson_data.get('phrases'):
            return []
        
        phrases = lesson_data['phrases']
        dialogue = []

 for i, phrase in enumerate(phrases[:5]):  # Use first 5 phrases
            if i % 2 == 0:
                speaker = "native"
            else:
                speaker = "learner"
            
            dialogue.append({
                "speaker": speaker,
                "text": phrase['thai_script'],
                "english": phrase['english'],
                "romanization": phrase.get('romanization', ''),
                "responses": []  # Will be filled with practice options
            })

return dialogue
    
    def get_response_options(self, thai_phrase: str, category: str) -> List[Dict]:
        """Generate response options for a Thai phrase"""
        lesson_data = self.lesson_manager.get_lessons_by_category(category)
        if not lesson_data or not lesson_data.get('phrases'):
            return []
        
        phrases = lesson_data['phrases']

        response_options = []

common_responses = [
            {"text": "Yes", "thai": "ใช่", "points": 5},
            {"text": "No", "thai": "ไม่", "points": 5},
            {"text": "Thank you", "thai": "ขอบคุณ", "points": 10},
            {"text": "Sorry, I don't understand", "thai": "ขอโทษ ผมไม่เข้าใจ", "points": 10}
        ]
        
        response_options.extend(common_responses)

 related_phrases = [p for p in phrases if p['thai_script'] != thai_phrase][:3]
        for phrase in related_phrases:
            response_options.append({
                "text": phrase['english'],
                "thai": phrase['thai_script'],
                "points": 15
            })

return response_options

if __name__ == "__main__":
    conv = ConversationMode()
    print("Conversation mode initialized!")
    print("Available scenarios:", conv.get_available_scenarios())
