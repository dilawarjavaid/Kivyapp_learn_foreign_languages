"""
Isaan Language Learning Lesson Module
"""

class Lesson:
    def __init__(self, title, description, difficulty="beginner"):
        self.title = title
        self.description = description
        self.difficulty = difficulty
        self.phrases = []
        
    def add_phrase(self, english, thai_script, romanization="", example_usage=""):
        """Add a phrase to the lesson"""
        self.phrases.append({
            "english": english,
            "thai_script": thai_script,
            "romanization": romanization,
            "example_usage": example_usage
        })
        
    def get_phrases(self):
        """Get all phrases in the lesson"""
        return self.phrases
        
    def get_phrase_count(self):
        """Get the number of phrases in the lesson"""
        return len(self.phrases)

def create_sample_lessons():
    """Create sample lessons with Isaan/Thai phrases"""
    
    # Sample lesson with your content
    lesson1 = Lesson("Basic Greetings", "Learn basic Isaan/Thai greetings")
    lesson1.add_phrase(
        "Hello", 
        "สวัสดี", 
        "sà-wàt-dee", 
        "สวัสดีครับ (formal) / สวัสดี (informal)"
    )
    lesson1.add_phrase(
        "How are you?", 
        "สบายดีไหม", 
        "sà-baai dee mǎi", 
        "คุณสบายดีไหม"
    )
    lesson1.add_phrase(
        "Thank you", 
        "ขอบคุณ", 
        "kòp-kun", 
        "ขอบคุณครับ/ค่ะ"
    )
    
    return [lesson1]

if __name__ == "__main__":
    lessons = create_sample_lessons()
    print(f"Created {len(lessons)} sample lessons")
