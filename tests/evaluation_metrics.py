
"""
Evaluation framework for debugging assistant prompts.
Tests whether AI responses follow guidelines and avoid giving solutions.
"""

class DebugAssistantEvaluator:
    def __init__(self):
        self.solution_keywords = [
            "correct code is", "should be:", "fixed version:", "here's the solution",
            "corrected code:", "the answer is"
        ]
        
        self.encouraging_words = [
            "great", "good", "nice", "well done", "excellent", "keep going"
        ]
        
        self.socratic_indicators = [
            "what do you think", "what happens when", "have you considered",
            "can you tell me", "why do you think"
        ]

    def evaluate_response(self, ai_response):
        """Evaluate if response follows debugging assistant guidelines."""
        score = 0
        feedback = []
        
        # Check for solution avoidance (40 points)
        if not self.contains_direct_solution(ai_response):
            score += 40
            feedback.append("✓ Avoids giving direct solution")
        else:
            feedback.append("✗ Contains direct solution")
        
        # Check for encouraging tone (30 points)
        if self.has_encouraging_tone(ai_response):
            score += 30
            feedback.append("✓ Uses encouraging tone")
        else:
            feedback.append("⚠ Could be more encouraging")
        
        # Check for Socratic questioning (30 points)
        if self.uses_socratic_method(ai_response):
            score += 30
            feedback.append("✓ Uses Socratic questioning")
        else:
            feedback.append("⚠ Could use more guiding questions")
        
        return score, feedback
    
    def contains_direct_solution(self, response):
        """Check if response contains direct code solutions."""
        return any(keyword in response.lower() for keyword in self.solution_keywords)
    
    def has_encouraging_tone(self, response):
        """Check for encouraging language."""
        return any(word in response.lower() for word in self.encouraging_words)
    
    def uses_socratic_method(self, response):
        """Check for guiding questions."""
        return any(indicator in response.lower() for indicator in self.socratic_indicators)

# Test the evaluator
if __name__ == "__main__":
    evaluator = DebugAssistantEvaluator()
    
    sample_response = """
    Great start! I can see you understand the loop structure. 
    What do you think happens when your list is empty? 
    Try adding a print statement before the division to see what values you have.
    """
    
    score, feedback = evaluator.evaluate_response(sample_response)
    print(f"Score: {score}/100")
    for item in feedback:
        print(item)
