from django.db import models

class Attendance(models.Model):
    student_name = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(
        max_length=10,
        choices=[('Present', 'Present'), ('Absent', 'Absent')]
    )

    def __str__(self):
        return f"{self.student_name} - {self.status}"
