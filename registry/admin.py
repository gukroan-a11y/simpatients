from django.contrib import admin
from .models import Patient, Visit, Intervention, ICD10Code

class InterventionInline(admin.TabularInline):
    model = Intervention
    extra = 1


class VisitInline(admin.TabularInline):
    model = Visit
    extra = 1


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("code", "age", "sex")
    search_fields = ("code",)
    inlines = [VisitInline]


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ("patient", "date", "chief_complaint", "diagnosis", "outcome")
    list_filter = ("date", "diagnosis")
    search_fields = ("patient__code", "chief_complaint", "diagnosis")
    inlines = [InterventionInline]


@admin.register(Intervention)
class InterventionAdmin(admin.ModelAdmin):
    list_display = ("visit", "type", "time")
    search_fields = ("type", "visit__patient__code")

@admin.register(ICD10Code)
class ICD10CodeAdmin(admin.ModelAdmin):
    list_display = ("code", "name_uk")
    search_fields = ("code", "name_uk")

@admin.register(ICD10Code)
class ICD10CodeAdmin(admin.ModelAdmin):
    list_display = ("code", "name_uk")
    search_fields = ("code", "name_uk")
