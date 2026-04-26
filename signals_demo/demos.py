"""
Demo runner for all three signal questions.
Run from Django shell:

    python manage.py shell
    >>> from signals_demo.demos import demo_q1, demo_q2, demo_q3
    >>> demo_q1()
    >>> demo_q2()
    >>> demo_q3()
"""

import threading
import time

from django.db import transaction

from .models import LogEntry, MyModel


def demo_q1():
    """
    QUESTION 1: Proves signals are SYNCHRONOUS.

    Expected output:
        Caller: BEFORE save — time: 1700000000.00
        [Q1] Signal handler START  — time: 1700000000.00
        [Q1] Signal handler END    — time: 1700000002.00   ← 2s later
        Caller: AFTER  save — time: 1700000002.00          ← waited!
    """
    print("\n" + "=" * 55)
    print("Q1 DEMO — Synchronous Signal Execution")
    print("=" * 55)
    print(f"Caller: BEFORE save — time: {time.time():.2f}")
    MyModel.objects.create(name="q1_test")
    print(f"Caller: AFTER  save — time: {time.time():.2f}")
    print("→ AFTER save printed only after signal finished = SYNCHRONOUS\n")


def demo_q2():
    """
    QUESTION 2: Proves signals run in the SAME THREAD as the caller.

    Expected output:
        Caller thread ID        : 140234567890
        [Q2] Signal handler thread ID : 140234567890   ← identical!
    """
    print("\n" + "=" * 55)
    print("Q2 DEMO — Same Thread")
    print("=" * 55)
    print(f"Caller thread ID        : {threading.get_ident()}")
    MyModel.objects.create(name="q2_test")
    print("→ Both thread IDs are identical = SAME THREAD\n")


def demo_q3():
    """
    QUESTION 3: Proves signals run in the SAME DATABASE TRANSACTION.

    Expected output:
        [Q3] LogEntry created inside signal for 'q3_test'
        MyModel count  : 0   ← rolled back
        LogEntry count : 0   ← also rolled back (same transaction!)
    """
    print("\n" + "=" * 55)
    print("Q3 DEMO — Same Database Transaction")
    print("=" * 55)
    try:
        with transaction.atomic():
            MyModel.objects.create(name="q3_test")
            # Signal fires here and creates a LogEntry
            # Now we force a rollback of the whole transaction
            transaction.set_rollback(True)
    except Exception:
        pass

    mymodel_count = MyModel.objects.filter(name="q3_test").count()
    logentry_count = LogEntry.objects.filter(message__contains="q3_test").count()

    print(f"MyModel count  : {mymodel_count}   ← rolled back")
    print(f"LogEntry count : {logentry_count}   ← also rolled back!")
    print("→ Both are 0 = they shared the SAME TRANSACTION\n")
