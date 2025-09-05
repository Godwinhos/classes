class Students:
    def __init__(self,firstname,lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.score = []
    def fullname(self):
        return f"firstname {self.firstname} lastname {self.lastname}"
    def add_score(self,new_score):
        self.score.append(new_score)
    def highest_score(self):
        return max(self.score)
    def lower_score(self):
        return min(self.score)
joe = Students("joe", "sam")


joe.add_score(6)
joe.add_score(5)
joe.add_score(15)

print(joe.fullname())
print(joe.score)
print(joe.highest_score())
print(joe.lower_score())

print(f"{joe.fullname()}{joe.score}{joe.highest_score()}{joe.lower_score()}")

