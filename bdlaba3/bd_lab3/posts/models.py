from django.db import models
import datetime

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    description = models.TextField()
    credits = models.IntegerField()

    class Meta:
        db_table = 'courses'

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    class Meta:
        db_table = 'students'

class StudentCourse(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    grade = models.DecimalField(max_digits=3, decimal_places=2)
    enrollment_date = models.DateField(default=datetime.date.today)

    class Meta:
        db_table = 'student_courses'

class Trip(models.Model):
    trip_number = models.IntegerField(primary_key=True)
    city = models.CharField(max_length=100)
    train_number = models.CharField(max_length=20)

    class Meta:
        db_table = 'trips'
        managed = False


class Ticket(models.Model):
    trip = models.ForeignKey(
        Trip,
        on_delete=models.CASCADE,
        db_column='trip_number'
    )
    seat_number = models.IntegerField(primary_key=True)
    last_name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'tickets'
        managed = False