from abc import ABC, abstractmethod
from dataclasses import dataclass


# =========================
# МОДЕЛИ
# =========================

@dataclass
class Student:
    id: int
    name: str


@dataclass
class Subject:
    id: int
    title: str


@dataclass
class Grade:
    student_id: int
    subject_id: int
    value: int


# =========================
# ЖУРНАЛ
# =========================

class Journal(ABC):
    @abstractmethod
    def add_student(self, student: Student):
        pass

    @abstractmethod
    def add_subject(self, subject: Subject):
        pass

    @abstractmethod
    def add_grade(self, grade: Grade):
        pass

    @abstractmethod
    def get_grades(self) -> list[Grade]:
        pass


class SchoolJournal(Journal):
    def __init__(self):
        self.students: list[Student] = []
        self.subjects: list[Subject] = []
        self.grades: list[Grade] = []

    def add_student(self, student: Student):
        self.students.append(student)

    def add_subject(self, subject: Subject):
        self.subjects.append(subject)

    def add_grade(self, grade: Grade):
        self.grades.append(grade)

    def get_grades(self) -> list[Grade]:
        return self.grades


# =========================
# АЛГОРИТМ СТАТИСТИКИ
# =========================

class StatisticsAlgorithm(ABC):
    @abstractmethod
    def calculate(self, values: list[int]) -> float:
        pass


class AverageStatistics(StatisticsAlgorithm):
    def calculate(self, values: list[int]) -> float:
        if not values:
            return 0.0

        return sum(values) / len(values)


# =========================
# СЕРВИС СТАТИСТИКИ
# =========================

class StatisticsService:
    def __init__(
        self,
        journal: Journal,
        algorithm: StatisticsAlgorithm
    ):
        self.journal = journal
        self.algorithm = algorithm

    def get_student_average(self, student_id: int) -> float:
        grades = [
            grade.value
            for grade in self.journal.get_grades()
            if grade.student_id == student_id
        ]

        return self.algorithm.calculate(grades)

    def get_subject_average(self, subject_id: int) -> float:
        grades = [
            grade.value
            for grade in self.journal.get_grades()
            if grade.subject_id == subject_id
        ]

        return self.algorithm.calculate(grades)


# =========================
# УВЕДОМЛЕНИЯ
# =========================

class Notifier(ABC):
    @abstractmethod
    def send(self, message: str):
        pass


class ConsoleNotifier(Notifier):
    def send(self, message: str):
        print(message)


# =========================
# МОНИТОРИНГ
# =========================

class PerformanceMonitor:
    def __init__(
        self,
        statistics: StatisticsService,
        notifier: Notifier,
        threshold: float = 3.5
    ):
        self.statistics = statistics
        self.notifier = notifier
        self.threshold = threshold

    def check_student(self, student: Student):
        average = self.statistics.get_student_average(student.id)

        if average < self.threshold:
            self.notifier.send(
                f"Внимание! Средний балл ученика "
                f"{student.name}: {average:.2f}"
            )


# =========================
# ИСПОЛЬЗОВАНИЕ
# =========================

journal = SchoolJournal()

student1 = Student(1, "Антон")
student2 = Student(2, "Мария")

math = Subject(1, "Математика")
physics = Subject(2, "Физика")

journal.add_student(student1)
journal.add_student(student2)

journal.add_subject(math)
journal.add_subject(physics)


algorithm = AverageStatistics()

statistics = StatisticsService(
    journal,
    algorithm
)

notifier = ConsoleNotifier()

monitor = PerformanceMonitor(
    statistics,
    notifier
)


journal.add_grade(Grade(1, 1, 5))
monitor.check_student(student1)

journal.add_grade(Grade(1, 2, 2))
monitor.check_student(student1)

journal.add_grade(Grade(1, 1, 2))
monitor.check_student(student1)


print(
    "Средний Антона:",
    statistics.get_student_average(1)
)

print(
    "Средний по математике:",
    statistics.get_subject_average(1)
)