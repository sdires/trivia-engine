import html


class TriviaBrain:
    def __init__(self, q_list: list):
        """Initializes the backend game session tracking scores,
        current indexes, and housing the source question object bank.
        """
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question = None

    def still_has_questions(self) -> bool:
        """PUBLIC CORE: Evaluates whether the current question index has reached
        the maximum limit of the question database array. Returns True or False.
        """
        return self.question_number < len(self.question_list)

    def next_question(self) -> str:
        """PUBLIC CORE: Increments the index tracker, pulls the targeted Question object,
        unescapes HTML character junk, and returns a formatted question prompt string.
        """
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1

        # Clean HTML specific character representations (e.g., converting &quot; into ")
        q_text = html.unescape(self.current_question.text)
        return f"Q.{self.question_number}: {q_text}"

    def check_answer(self, user_answer: str) -> bool:
        """PUBLIC CORE: Performs a case-insensitive evaluation comparing the user's click selection
        against the ground truth answer. Increments the score tally on matching outcomes.
        """
        correct_answer = self.current_question.answer

        # Force lower-case alignment to ensure safe matching execution
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            return True
        else:
            return False