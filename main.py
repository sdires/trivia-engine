# ================================================================================================================
# THE TRIVIA ENGINE APP
# ================================================================================================================
from question_model import Question
from trivia_data import question_data
from trivia_brain import TriviaBrain
from trivia_ui import TriviaInterface

if __name__ == "__main__":

    question_bank = []
    for question in question_data:
        question_text = question["question"]
        question_answer = question["correct_answer"]
        new_question = Question(question_text, question_answer)
        question_bank.append(new_question)

    # Initialize components
    trivia_brain = TriviaBrain(question_bank)
    trivia_ui = TriviaInterface(trivia_brain)




