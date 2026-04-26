"""
Django Signals Demo — Accuknox Assignment
==========================================

Question 1: Are Django signals synchronous or asynchronous?
    → SYNCHRONOUS. The caller waits for the handler to finish before continuing.

Question 2: Do Django signals run in the same thread as the caller?
    → YES. Both the caller and handler share the same thread ID.

Question 3: Do Django signals run in the same database transaction as the caller?
    → YES. Rolling back the outer transaction also rolls back work done inside the signal.
"""

import threading
import time

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import LogEntry, MyModel


# ---------------------------------------------------------------------------
# Question 1 — Synchronous execution proof
# ---------------------------------------------------------------------------
@receiver(post_save, sender=MyModel)
def q1_synchronous_handler(sender, instance, created, **kwargs):
    """
    We sleep for 2 seconds inside the handler.
    If signals were async, the caller would continue immediately.
    If signals are sync, the caller waits — which is what happens.

    Proof: run demo_q1() and observe the timestamps.
    """
    if not created:
        return
    print(f"[Q1] Signal handler START  — time: {time.time():.2f}")
    time.sleep(2)
    print(f"[Q1] Signal handler END    — time: {time.time():.2f}")


# ---------------------------------------------------------------------------
# Question 2 — Same thread proof
# ---------------------------------------------------------------------------
@receiver(post_save, sender=MyModel)
def q2_same_thread_handler(sender, instance, created, **kwargs):
    """
    We print the thread ID inside the handler.
    The caller also prints its thread ID.
    Both are identical → same thread.
    """
    if not created:
        return
    print(f"[Q2] Signal handler thread ID : {threading.get_ident()}")


# ---------------------------------------------------------------------------
# Question 3 — Same database transaction proof
# ---------------------------------------------------------------------------
@receiver(post_save, sender=MyModel)
def q3_same_transaction_handler(sender, instance, created, **kwargs):
    """
    We create a LogEntry inside the signal handler.
    If the outer transaction rolls back, LogEntry disappears too.
    This proves both operations share the same transaction.
    """
    if not created:
        return
    LogEntry.objects.create(message=f"Signal fired for: {instance.name}")
    print(f"[Q3] LogEntry created inside signal for '{instance.name}'")
