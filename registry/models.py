from django.db import models


class Patient(models.Model):
    code = models.CharField(
        max_length=50,
        unique=True,
        help_text="Код пацієнта (наприклад, SP-001)"
    )
    age = models.PositiveIntegerField(help_text="Вік, років")
    sex = models.CharField(
        max_length=10,
        choices=[
            ("male", "Чоловіча"),
            ("female", "Жіноча"),
            ("other", "Інша/не вказано"),
        ],
        default="male"
    )
    notes = models.TextField(blank=True, null=True, help_text="Додаткова інформація")

    def __str__(self):
        return f"{self.code} ({self.age} р.)"


class ICD10Code(models.Model):
    code = models.CharField(
        max_length=10,
        unique=True,
        help_text="Код МКХ-10 (наприклад, J45.0)"
    )
    name_uk = models.CharField(
        max_length=255,
        help_text="Назва діагнозу українською"
    )

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} — {self.name_uk}"


class Visit(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="visits")
    date = models.DateField(help_text="Дата заняття/кейсу")
    location = models.CharField(
        max_length=100,
        blank=True,
        help_text="Місце (наприклад, СЦ ТНМУ, відділення тощо)"
    )
    chief_complaint = models.CharField(
        max_length=255,
        help_text="Основна скарга / причина звернення"
    )

    # НОВЕ: діагноз за МКХ-10
    diagnosis_code = models.ForeignKey(
        ICD10Code,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="visits",
        help_text="Діагноз за МКХ-10"
    )

    # СТАРЕ: текстовий діагноз — залишаємо для гнучкості
    diagnosis = models.CharField(
        max_length=255,
        blank=True,
        help_text="Текстовий діагноз (за бажанням)"
    )

    outcome = models.CharField(
        max_length=255,
        blank=True,
        help_text="Результат (стабілізація, переведення, виписка тощо)"
    )
    notes = models.TextField(blank=True, null=True, help_text="Примітки по візиту")

    def __str__(self):
        return f"Візит {self.patient.code} від {self.date}"


class Intervention(models.Model):
    visit = models.ForeignKey(Visit, on_delete=models.CASCADE, related_name="interventions")
    time = models.TimeField(blank=True, null=True, help_text="Час виконання (за бажанням)")
    type = models.CharField(
        max_length=100,
        help_text="Тип втручання (інтубація, NIV, адреналін, IO-доступ тощо)"
    )
    details = models.TextField(
        blank=True,
        help_text="Деталі: дози, шлях введення, обладнання"
    )

    def __str__(self):
        return f"{self.type} ({self.visit.patient.code})"
