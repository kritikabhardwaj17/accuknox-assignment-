from django.db import models


class MyModel(models.Model):
    """
    Used for Question 1 (synchronous) and Question 2 (same thread).
    """
    name = models.CharField(max_length=100)

    class Meta:
        app_label = 'signals_demo'

    def __str__(self):
        return self.name


class LogEntry(models.Model):
    """
    Used for Question 3 (same database transaction).
    A LogEntry is created inside the signal handler so we can verify
    it gets rolled back together with MyModel when the transaction rolls back.
    """
    message = models.CharField(max_length=200)

    class Meta:
        app_label = 'signals_demo'

    def __str__(self):
        return self.message
