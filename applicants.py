class Applicant:
    def __init__(self, full_name, program, score):
        self.full_name = full_name
        self.program = program
        self.score = score

    def __str__(self):
        return f"{self.full_name} | {self.program} | баллы: {self.score}"


class ApplicantList:
    def __init__(self):
        self.items = []

    def add(self, applicant):
        self.items.append(applicant)

    def get_all(self):
        return self.items

    def count(self):
        return len(self.items)
