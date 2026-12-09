from django.db import models

# Create your models here.
class SeatingChart(models.Model):
    """One seating plan for one event. Only the chart marked 'active' shows on the website."""
    name = models.CharField(max_length=150)
    is_active = models.BooleanField(default=False, help_text="Tick to show this chart on the website.")

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.is_active:                      # only one chart can be shown at a time
            SeatingChart.objects.exclude(pk=self.pk).update(is_active=False)


class SeatingTable(models.Model):
    chart = models.ForeignKey(SeatingChart, null=True, blank=True, on_delete=models.SET_NULL,
                              related_name='tables')   # empty = an old table, kept but never shown
    name = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField(default=8)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def guest_count(self):
        return self.guests.count()


class SeatingGuest(models.Model):
    table = models.ForeignKey(SeatingTable, on_delete=models.CASCADE, related_name='guests')
    name = models.CharField(max_length=255)
    seat = models.PositiveSmallIntegerField(null=True, blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} → {self.table.name}"