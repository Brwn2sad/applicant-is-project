from applicants import Applicant, ApplicantList


def main():
    applicants = ApplicantList()

    applicants.add(Applicant("Иванов Иван", "Прикладная информатика", 220))
    applicants.add(Applicant("Петрова Анна", "Бизнес-информатика", 240))

    print("Информационная система 'Абитуриент'")
    print("Список заявлений:")

    for item in applicants.get_all():
        print(item)

    print("Всего заявлений:", applicants.count())


if __name__ == "__main__":
    main()
