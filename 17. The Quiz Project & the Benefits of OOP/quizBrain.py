class QuizBrain:

    def __init__(self, qList):
        self.questionNumber = 0
        self.score = 0
        self.questionList = qList


    def nextQuestion(self):
        currentQuestion = self.questionList[self.questionNumber]
        self.questionNumber += 1
        userAnswer = input(f"Q.{self.questionNumber}: {currentQuestion.text} (True/False)?: ")
        self.checkAnswer(userAnswer, currentQuestion.answer)
        

    def stillHasQuestion(self):
        return self.questionNumber < len(self.questionList)
    
    def checkAnswer(self, userAnswer, correctAnswer):
        if userAnswer.lower() == correctAnswer.lower():
            self.score += 1
            print("You got it right!")
        else:
            print("That's wrong!")
        
        print(f"The corect answer was: {correctAnswer}")
        print(f"Your Current Score is: {self.score}/{self.questionNumber}\n")


