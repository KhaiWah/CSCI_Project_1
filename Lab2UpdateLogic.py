from PyQt6.QtWidgets import *
from Lab2Update import *
import csv


class Logic(QMainWindow, Ui_Lab2):
    def __init__(self) -> None:
        """Set visible is false so that the label and text is only shown and accessible when it's true"""
        super().__init__()
        self.setupUi(self)

        self.submit.clicked.connect(lambda: self.submit_f())
        self.score_submit.clicked.connect(lambda: self.submit_score())
        self.nostudrop.currentTextChanged.connect(lambda: self.dropdown_change())
        self.inputscrone.setVisible(False)
        self.inputscrtwo.setVisible(False)
        self.inputscrthree.setVisible(False)
        self.inputscrfour.setVisible(False)

        self.textscrone.setVisible(False)
        self.textscrtwo.setVisible(False)
        self.textscrthree.setVisible(False)
        self.textscrfour.setVisible(False)

        self.score_submit.setVisible(False)

    def submit_f(self) -> None:
        first_name = self.Inputname.text().strip()
        last_name = self.Inputlastname.text().strip()

        if first_name == "" or last_name == "":
            self.output.setText("Please fill out the name section")
            return None
        else:
            overall_name = f"{first_name} {last_name}"
            self.output.setText(f"Hello {overall_name}")
            self.score_submit.setVisible(True)
            self.dropdown_change()
            return overall_name
    """Function created to build around the dropdown changes from google"""

    def dropdown_change(self) -> None:
        first_name = self.Inputname.text().strip()
        last_name = self.Inputlastname.text().strip()
        if first_name == "" or last_name == "":
            return
        num_attempts = self.nostudrop.currentText().strip()

        if num_attempts == "1":
            self.textscrone.setVisible(True)
            self.inputscrone.setVisible(True)
            self.textscrtwo.setVisible(False)
            self.inputscrtwo.setVisible(False)
            self.textscrthree.setVisible(False)
            self.inputscrthree.setVisible(False)
            self.textscrfour.setVisible(False)
            self.inputscrfour.setVisible(False)

        elif num_attempts == "2":
            self.textscrone.setVisible(True)
            self.inputscrone.setVisible(True)
            self.textscrtwo.setVisible(True)
            self.inputscrtwo.setVisible(True)
            self.textscrthree.setVisible(False)
            self.inputscrthree.setVisible(False)
            self.textscrfour.setVisible(False)
            self.inputscrfour.setVisible(False)

        elif num_attempts == "3":
            self.textscrone.setVisible(True)
            self.inputscrone.setVisible(True)
            self.textscrtwo.setVisible(True)
            self.inputscrtwo.setVisible(True)
            self.textscrthree.setVisible(True)
            self.inputscrthree.setVisible(True)
            self.textscrfour.setVisible(False)
            self.inputscrfour.setVisible(False)

        elif num_attempts == "4":
            self.textscrone.setVisible(True)
            self.inputscrone.setVisible(True)
            self.textscrtwo.setVisible(True)
            self.inputscrtwo.setVisible(True)
            self.textscrthree.setVisible(True)
            self.inputscrthree.setVisible(True)
            self.textscrfour.setVisible(True)
            self.inputscrfour.setVisible(True)

    def submit_score(self) -> None:
        """Selection of attempts on dropdown and manual inputs to the scores, set visible is true so the labels and text can be displayed"""
        name = self.submit_f()
        if name is None:
            return

        num_attempts = self.nostudrop.currentText().strip()
        score_one_empty = self.inputscrone.text().strip()
        score_two_empty = self.inputscrtwo.text().strip()
        score_three_empty = self.inputscrthree.text().strip()
        score_four_empty = self.inputscrfour.text().strip()

        scores = []

        if num_attempts == "1":
            if score_one_empty == "":
                self.output.setText("Please fill out first score")
                return
            try:
                score_one = int(score_one_empty)
                scores.append(score_one)
            except ValueError:
                self.output.setText("Your score value is invalid")
                return

        elif num_attempts == "2":
            self.textscrtwo.setVisible(True)
            self.inputscrtwo.setVisible(True)
            if score_one_empty == "" or score_two_empty == "":
                self.output.setText("Please fill out both scores")
                return
            try:
                score_one= int(score_one_empty)
                score_two = int(score_two_empty)
                scores.append(score_one)
                scores.append(score_two)
            except ValueError:
                self.output.setText("Your score value is invalid")
                return

        elif num_attempts == "3":
            self.textscrthree.setVisible(True)
            self.inputscrthree.setVisible(True)
            if score_one_empty == "" or score_two_empty == "" or score_three_empty == "":
                self.output.setText("Please fill out all three score")
                return
            try:
                score_one = int(score_one_empty)
                score_two= int(score_two_empty)
                score_three= int(score_three_empty)
                scores.append(score_one)
                scores.append(score_two)
                scores.append(score_three)
            except ValueError:
                self.output.setText("Your score value is invalid")
                return

        elif num_attempts == "4":
            self.textscrfour.setVisible(True)
            self.inputscrfour.setVisible(True)
            if (
                score_one_empty == ""
                or score_two_empty == ""
                or score_three_empty == ""
                or score_four_empty == ""
            ):
                self.output.setText("Please fill out all four score")
                return
            try:
                score_one = int(score_one_empty)
                score_two = int(score_two_empty)
                score_three= int(score_three_empty)
                score_four= int(score_four_empty)
                scores.append(score_one)
                scores.append(score_two)
                scores.append(score_three)
                scores.append(score_four)
            except ValueError:
                self.output.setText("Your score value is invalid")
                return

        else:
            return

        duplicate_found = False
        try:
            with open("data.csv", "r", newline="") as csvfile:
                reader = csv.reader(csvfile)
                for row in reader:
                    if len(row) >= 2 and row[0].strip().lower() == name.lower():
                        duplicate_found = True
                        break
        except FileNotFoundError:
            pass

        if duplicate_found:
            self.output.setText("This user has already been entered")
            return

        best_score = max(scores)
        final_result = f"Student: {name} | Best Score: {best_score}\n"

        for attempt_num, score_as_int in enumerate(scores, start=1):
            if score_as_int >= best_score - 10:
                grade = "A"
            elif score_as_int >= best_score - 20:
                grade = "B"
            elif score_as_int >= best_score - 30:
                grade = "C"
            elif score_as_int >= best_score - 40:
                grade = "D"
            else:
                grade = "F"
            final_result += f"Attempt {attempt_num}: {score_as_int} | Grade: {grade}\n"


        with open("data.csv", "a", newline="") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([name, best_score])

        self.output.setText(final_result)
