from django.shortcuts import render
from .models import Course, Student, StudentCourse, Ticket, Trip
from django.db.models import Count, Avg, Min, Max, F
from django.db.models.functions import Round
from django.db.models.functions import ExtractYear

def index(request):
    courses = Course.objects.all()
    return render(request, "courses.html", {"courses": courses})

def students_list(request):
    students = Student.objects.all()
    return render(request, "students.html", {"students": students})

def enrollments(request):
    enrollments = StudentCourse.objects.select_related("student", "course")
    return render(request, "enrollments.html", {"enrollments": enrollments})

def olap_by_course(request):
    data = StudentCourse.objects.values(
        Курс=F("course__course_name")
    ).annotate(
        Количество=Count("id"),
        Средняя_оценка=Round(Avg("grade"), 2),
        Минимум=Min("grade"),
        Максимум=Max("grade")
    )

    return render(request, "olap.html", {
        "data": data,
        "title": "По курсам"
    })

def olap_by_student(request):
    data = StudentCourse.objects.values(
        Студент=F("student__first_name")
    ).annotate(
        Количество=Count("id"),
        Средняя_оценка=Round(Avg("grade"), 2),
        Минимум=Min("grade"),
        Максимум=Max("grade")
    )

    return render(request, "olap.html", {
        "data": data,
        "title": "По студентам"
    })

def olap_by_year(request):
    data = StudentCourse.objects.values(
        Год=F("enrollment_date__year")
    ).annotate(
        Количество=Count("id"),
        Средняя_оценка=Round(Avg("grade"), 2),
        Минимум=Min("grade"),
        Максимум=Max("grade")
    )

    return render(request, "olap.html", {
        "data": data,
        "title": "По годам"
    })

def olap_slice_course(request):
    courses = Course.objects.all()
    course_id = request.GET.get("course_id")

    data = []

    if course_id:
        data = StudentCourse.objects.filter(
            course_id=course_id
        ).select_related("student").values(
            "student__first_name",
            "student__last_name",
            "grade"
        )

    return render(request, "olap_slice_course.html", {
        "courses": courses,
        "data": data
    })

def olap_slice_student(request):
    students = Student.objects.all()
    student_id = request.GET.get("student_id")

    data = []

    if student_id:
        data = StudentCourse.objects.filter(
            student_id=student_id
        ).select_related("course").values(
            "course__course_name",
            "grade",
            "enrollment_date"
        )

    return render(request, "olap_slice_student.html", {
        "students": students,
        "data": data
    })

def olap_cube(request):
    data = StudentCourse.objects.values(
        Курс=F("course__course_name"),
        Студент=F("student__first_name"),
        Оценка=F("grade")
    )

    return render(request, "olap.html", {
        "data": data,
        "title": "Куб"
    })

def trips_list(request):
    trips = Trip.objects.using('train_db').all()
    return render(request, "trips.html", {"trips": trips})


def tickets_list(request):
    tickets = Ticket.objects.using('train_db').select_related("trip")
    return render(request, "tickets.html", {"tickets": tickets})

def train_rollup_trips(request):
    data = Ticket.objects.using('train_db').values(
        Город=F("trip__city"),
        Поезд=F("trip__train_number")
    ).annotate(
        Количество=Count("seat_number"),
        Средняя_цена=Round(Avg("price"), 2),
        Минимум=Min("price"),
        Максимум=Max("price")
    )

    return render(request, "olap.html", {
        "data": data,
        "title": "По поездкам"
    })

def train_rollup_passengers(request):
    data = Ticket.objects.using('train_db').values(
        Пассажир=F("last_name")
    ).annotate(
        Количество=Count("seat_number"),
        Средняя_цена=Round(Avg("price"), 2),
        Минимум=Min("price"),
        Максимум=Max("price")
    )

    return render(request, "olap.html", {
        "data": data,
        "title": "По пассажирам"
    })

def train_slice_trip(request):
    trips = Trip.objects.using('train_db').all()
    trip_id = request.GET.get("trip_id")

    data = []

    if trip_id:
        data = Ticket.objects.using('train_db').filter(
            trip_id=trip_id
        ).values(
            "seat_number",
            "last_name",
            "price"
        )

    return render(request, "train_slice_trip.html", {
        "trips": trips,
        "data": data
    })

def train_slice_passenger(request):
    names = Ticket.objects.using('train_db').values_list(
        "last_name", flat=True
    ).distinct()

    last_name = request.GET.get("last_name")

    data = []

    if last_name:
        data = Ticket.objects.using('train_db').filter(
            last_name=last_name
        ).select_related("trip").values(
            "trip__city",
            "trip__train_number",
            "seat_number",
            "price"
        )

    return render(request, "train_slice_passenger.html", {
        "names": names,
        "data": data
    })

def train_cube(request):
    data = Ticket.objects.using('train_db').values(
        Город=F("trip__city"),
        Поезд=F("trip__train_number"),
        Пассажир=F("last_name"),
        Цена=F("price")
    )

    return render(request, "olap.html", {
        "data": data,
        "title": "Куб поездов"
    })