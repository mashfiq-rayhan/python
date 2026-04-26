from questionModel import Question
from data import questionData
from quizBrain import QuizBrain


questionBank = []

for question in questionData:
    questionText = question["text"]
    questionAnswer = question["answer"]
    newQuestion = Question(questionText, questionAnswer)
    questionBank.append(newQuestion)


quiz = QuizBrain(questionBank)

while quiz.stillHasQuestion():
    quiz.nextQuestion()

print("You Have completed the quiz")
print(f"Your final score is: {quiz.score}/{quiz.questionNumber}")
















# class User:
    
#     def __init__(self, user_id, username):
#         self.id = user_id
#         self.username = username
#         self.followers = 0
#         self.following = 0
#         print("new user being created")

    
#     def follow(self, user):
#         user.followers += 1
#         self.following += 1

# user1 = User("001", "Mash")
# user2 = User("002", "Ray")

# user1.follow(user2)

# print(user1.followers)
# print(user1.following)

# print(user2.followers)
# print(user2.following)