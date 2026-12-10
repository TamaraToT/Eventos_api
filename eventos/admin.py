from django.contrib import admin
from .models import Evento, Inscripcion

class InscripcionInline(admin.TabularInline):
    model = Inscripcion
    extra = 0
    readonly_fields = ("usuario", "cantidad", "creada")

@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ("usuario", "evento", "cantidad", "creada")
    list_filter = ("evento",)
    search_fields = ("usuario _username", "evento _nombre")