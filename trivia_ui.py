from tkinter import *
import os
from trivia_brain import TriviaBrain

THEME_COLOR = "#375362"
FONT_NAME = "Arial"


class TriviaInterface:
    def __init__(self, trivia_brain: TriviaBrain):
        """Initializes the graphical workspace, links backing engines, and fires the launch sequence."""
        self.quiz_brain = trivia_brain
        self.answer_timer = None

        # 1. Initialize the main root window framework
        self.window = Tk()
        self.window.title("TRIVIA")
        self.window.config(bg=THEME_COLOR, padx=20, pady=20)

        # Calculate the absolute directory path to locate system textures safely from anywhere
        self.base_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in locals() else os.getcwd()

        # 2. Call the internal setup worker to construct canvas matrices and buttons
        self._create_widgets()

        # 3. Pull the very first question to display immediately on launch
        self._get_next_question()

        # 4. Hand execution control over to the Tkinter continuous background loop
        self.window.mainloop()

    # ======================================================================================
    # 🧱 INTERNAL STATE HELPERS (Protected Methods prefixed with '_')
    # ======================================================================================

    def _create_widgets(self):
        """INTERNAL: Draws the canvas layout, labels, and sets up defensive fallback buttons
        if image assets are missing or corrupted.
        """
        self.canvas = Canvas(self.window, width=300, height=250, bg="white", highlightthickness=0)

        # Score Tracking Label (Top Right)
        self.score_label = Label(self.window, text="Score: 0", bg=THEME_COLOR, fg="white", font=(FONT_NAME, 15))
        self.score_label.grid(row=0, column=1)

        # Question text wrapper centered inside the white canvas matrix
        self.question = self.canvas.create_text(150, 125, text="Some question text.", fill=THEME_COLOR,
                                                width=280, font=(FONT_NAME, 16, "italic"))
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        # Defensive Asset Check: Try loading the TRUE button image, fallback to text on failure
        try:
            self.check_button_image = PhotoImage(file=os.path.join(self.base_dir, "images", "true.png"))
            self.true_button = Button(image=self.check_button_image, highlightthickness=0,
                                      command=self.handle_true_button)
        except (FileNotFoundError, TclError):
            self.true_button = Button(text="✔ True", font=(FONT_NAME, 14, "bold"), bg="green", fg="white",
                                      command=self.handle_true_button)
        self.true_button.grid(row=2, column=0)

        # Defensive Asset Check: Try loading the FALSE button image, fallback to text on failure
        try:
            self.x_button_image = PhotoImage(file=os.path.join(self.base_dir, "images", "false.png"))
            self.false_button = Button(image=self.x_button_image, highlightthickness=0,
                                       command=self.handle_false_button)
        except (FileNotFoundError, TclError):
            self.false_button = Button(text="✖ False", font=(FONT_NAME, 14, "bold"), bg="red", fg="white",
                                       command=self.handle_false_button)
        self.false_button.grid(row=2, column=1)

    def _get_next_question(self):
        """INTERNAL: Resets canvas background back to neutral white and requests a fresh question
        string from the backend engine. Routes to termination panel if no questions remain.
        """
        self.canvas.config(bg="white")

        # 🔓 RE-ENABLE BUTTONS: Ready for the next question
        self.true_button.config(state="normal")
        self.false_button.config(state="normal")

        if self.quiz_brain.still_has_questions():
            q_text = self.quiz_brain.next_question()
            self.canvas.itemconfig(self.question, text=q_text)
        else:
            self._done_with_quiz()

    def _done_with_quiz(self):
        """INTERNAL: Triggers the end-of-game sequence. Disables user input buttons and
        displays final cumulative scoring summary on the canvas matrix.
        """
        self.score_label.config(text=f"Score: {self.quiz_brain.score}/{self.quiz_brain.question_number}")
        remark = (f"You've completed the quiz!\n\n"
                  f"Your final score was:\n"
                  f"{self.quiz_brain.score} / {self.quiz_brain.question_number}")
        self.canvas.itemconfig(self.question, text=remark)
        self.true_button.config(state="disabled")
        self.false_button.config(state="disabled")

    def _green_canvas(self):
        """INTERNAL: Flashes canvas background green to reward a correct answer, then schedules
        a smooth 1-second delay execution before advancing the cards.
        """
        self.canvas.config(bg="green")
        self.answer_timer = self.window.after(1000, self._get_next_question)

    def _red_canvas(self):
        """INTERNAL: Flashes canvas background red to flag an incorrect answer, then schedules
        a smooth 1-second delay execution before advancing the cards.
        """
        self.canvas.config(bg="red")
        self.answer_timer = self.window.after(1000, self._get_next_question)

    # ======================================================================================
    # 🟡 EVENT-DRIVEN ENTRY POINTS (Public/Boundary Methods exposed to Tkinter loop)
    # ======================================================================================

    def update_canvas(self, correct_answer: bool):
        """PUBLIC BRIDGE: Coordinates immediate score increments on screen, safety-cancels any
        stray clock timers, and routes the interface state to either a red or green flash cycle.
        """
        self.score_label.config(text=f"Score: {self.quiz_brain.score}/{self.quiz_brain.question_number}")

        if self.answer_timer:
            self.window.after_cancel(self.answer_timer)

        if correct_answer:
            self._green_canvas()
        else:
            self._red_canvas()

    def handle_true_button(self):
        """PUBLIC BRIDGE: Fired explicitly when the user clicks 'True'. Submits selection to
        the data brain and forces canvas recalculation regardless of current loop position.
        """
        # 🔒 LOCK INPUT: Disable buttons instantly to prevent multiple rapid clicks
        self.true_button.config(state="disabled")
        self.false_button.config(state="disabled")

        if_correct = self.quiz_brain.check_answer("True")
        self.update_canvas(if_correct)

    def handle_false_button(self):
        """PUBLIC BRIDGE: Fired explicitly when the user clicks 'False'. Submits selection to
        the data brain and forces canvas recalculation regardless of current loop position.
        """
        # 🔒 LOCK INPUT: Disable buttons instantly to prevent multiple rapid clicks
        self.true_button.config(state="disabled")
        self.false_button.config(state="disabled")

        if_correct = self.quiz_brain.check_answer("False")
        self.update_canvas(if_correct)