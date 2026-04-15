from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("students/", views.students_list),
    path("enrollments/", views.enrollments),
    path("olap/course/", views.olap_by_course),
    path("olap/student/", views.olap_by_student),
    path("olap/year/", views.olap_by_year),
    path("olap/slice-course/", views.olap_slice_course),
    path("olap/slice-student/", views.olap_slice_student),
    path("olap/cube/", views.olap_cube),
    path("trains/", views.trips_list),
    path("tickets/", views.tickets_list),
    path("train/olap/trips/", views.train_rollup_trips),
    path("train/olap/passengers/", views.train_rollup_passengers),
    path("train/olap/slice-trip/", views.train_slice_trip),
    path("train/olap/slice-passenger/", views.train_slice_passenger),
    path("train/olap/cube/", views.train_cube),
]