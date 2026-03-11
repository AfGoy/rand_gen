import random
from datetime import date, timedelta
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

# -----------------------
# TABLES
# -----------------------

class Subject(Base):
    __tablename__ = "subjects"

    subject_id = Column(Integer, primary_key=True)
    subject_name = Column(String)
    weekly_hours = Column(Integer)

    teachers = relationship("Teacher", back_populates="subject")
    grades = relationship("Grade", back_populates="subject")


class Teacher(Base):
    __tablename__ = "teachers"

    teacher_id = Column(Integer, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)
    experience = Column(Integer)
    subject_id = Column(Integer, ForeignKey("subjects.subject_id"))

    subject = relationship("Subject", back_populates="teachers")
    classes = relationship("Class", back_populates="teacher")


class Class(Base):
    __tablename__ = "classes"

    class_id = Column(Integer, primary_key=True)
    class_name = Column(String)
    room_num = Column(Integer)
    class_teacher_id = Column(Integer, ForeignKey("teachers.teacher_id"))

    teacher = relationship("Teacher", back_populates="classes")
    students = relationship("Student", back_populates="class_")

class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)
    birth_date = Column(Date)
    class_id = Column(Integer, ForeignKey("classes.class_id"))

    class_ = relationship("Class", back_populates="students")
    grades = relationship("Grade", back_populates="student")


class Grade(Base):
    __tablename__ = "grades"

    grade_id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.student_id"))
    subject_id = Column(Integer, ForeignKey("subjects.subject_id"))
    grade = Column(Integer)
    grade_date = Column(Date)

    student = relationship("Student", back_populates="grades")
    subject = relationship("Subject", back_populates="grades")


# -----------------------
# DATABASE INIT
# -----------------------

engine = create_engine("sqlite:///school.db")
Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(engine)


# -----------------------
# RANDOM DATA
# -----------------------

first_names = [
"Ivan","Petr","Anna","Olga","Sergey","Maria","Ali","Tamerlan","Vladimir",
"Alexander","Dmitry","Nikolai","Andrey","Mikhail","Yuri","Pavel","Denis","Artem",
"Roman","Kirill","Maxim","Egor","Oleg","Vadim","Victor","Boris","Stepan",
"Ilya","Timur","Ruslan","Leonid","Konstantin","Gleb","Stanislav","Igor",
"Vladislav","Anton","Yaroslav","Nikita","Danil","Bogdan","Semyon","Arseny",
"Rodion","Savely","Timofey","Matvey","Mark","Lev","David","Arman","Emil",
"Albert","Robert","Ernest","Artur","Eduard","German","Valery","Anatoly",
"Grigory","Fyodor","Arkadey","Vsevolod","Yevgeny","Yakov","Sultan","Murad",
"Rinat","Ramil","Rashid","Iskander","Damir","Marat","Elmir","Karim","Samir",
"Azamat","Rustam","Ilshat","Kamil","Farid","Aziz","Said","Imran","Aydar",
"Alikhan","Zaur","Magomed","Shamil","Adam","Ibragim","Khasan","Osman","Suleiman",
"Fatima","Elena","Irina","Natalia","Tatiana","Svetlana","Yulia","Ekaterina"
]
last_names = [
"Ivanov","Petrov","Sidorov","Smirnov","Kuznetsov","Karaman","Zhigarev","Falev",
"Popov","Volkov","Sokolov","Lebedev","Kozlov","Novikov","Morozov","Solovyov",
"Vasiliev","Zaitsev","Pavlov","Semenov","Golubev","Vinogradov","Bogdanov",
"Vorobyov","Fedorov","Mikhailov","Belyaev","Tarasov","Belov","Komarov",
"Orlov","Kiselev","Makarov","Andreev","Nikolaev","Zakharov","Zhuravlev",
"Frolov","Krylov","Maximov","Filippov","Gusev","Karpov","Mironov","Chernov",
"Shiryaev","Gavrilov","Tikhonov","Sobolev","Baranov","Savelyev","Titov",
"Kulikov","Alexeev","Danilov","Sorokin","Antonov","Bykov","Gerasimov",
"Kondratiev","Kovalev","Iljin","Gromov","Yakovlev","Grigoriev","Loginov",
"Efimov","Korolev","Kolesnikov","Nikiforov","Konovalov","Lavrov","Kabanov",
"Belkin","Kudryavtsev","Shapovalov","Abramov","Klimov","Rogov","Maslov",
"Panin","Agapov","Borisov","Yermakov","Maltsev","Blinov","Kalinin",
"Karimov","Akhmetov","Sultanov","Magomedov","Ismailov","Rashidov",
"Yusupov","Akhmedov","Kadyrov","Tursunov","Abdullaev","Rakhimov",
"Usmanov","Nazarov","Gafurov","Polynin"
]

subjects_list = [
    "Math",
    "Physics",
    "Biology",
    "History",
    "Literature",
    "English"
]


# -----------------------
# FILL FUNCTIONS
# -----------------------

def fill_subjects():
    for name in subjects_list:
        subject = Subject(
            subject_name=name,
            weekly_hours=random.randint(1, 5)
        )
        session.add(subject)
    session.commit()


def fill_teachers(n=5000):
    subjects = session.query(Subject).all()

    for _ in range(n):
        teacher = Teacher(
            first_name=random.choice(first_names),
            last_name=random.choice(last_names),
            experience=random.randint(1, 40),
            subject=random.choice(subjects)
        )
        session.add(teacher)

    session.commit()


def fill_classes(n=167):
    teachers = session.query(Teacher).all()

    for i in range(n):
        c = Class(
            class_name=f"{5+i}A",
            room_num=random.randint(100, 400),
            teacher=random.choice(teachers)
        )
        session.add(c)

    session.commit()


def fill_students(n=5000):
    classes = session.query(Class).all()

    for _ in range(n):
        birth = date.today() - timedelta(days=random.randint(4000, 6000))

        student = Student(
            first_name=random.choice(first_names),
            last_name=random.choice(last_names),
            birth_date=birth,
            class_=random.choice(classes)
        )

        session.add(student)

    session.commit()


def fill_grades(n=20000):
    students = session.query(Student).all()
    subjects = session.query(Subject).all()

    for _ in range(n):
        g = Grade(
            student=random.choice(students),
            subject=random.choice(subjects),
            grade=random.randint(2, 5),
            grade_date=date.today() - timedelta(days=random.randint(0, 200))
        )

        session.add(g)

    session.commit()


# -----------------------
# RUN FILL
# -----------------------

if __name__ == "__main__":
    fill_subjects()
    fill_teachers()
    fill_classes()
    fill_students()
    fill_grades()

    print("Database filled with random data")
