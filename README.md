# Accuknox Assignment — Django Trainee

## Setup

```bash
pip install django
cd accuknox_project
python manage.py migrate
```

---

## Topic 1: Django Signals (Q1, Q2, Q3)

Run demos from Django shell:

```bash
python manage.py shell
```

```python
from signals_demo.demos import demo_q1, demo_q2, demo_q3

demo_q1()   # Proves signals are SYNCHRONOUS
demo_q2()   # Proves signals run in the SAME THREAD
demo_q3()   # Proves signals share the SAME DB TRANSACTION
```

### Expected Output

**Q1 — Synchronous:**
```
Caller: BEFORE save — time: 1700000000.00
[Q1] Signal handler START  — time: 1700000000.00
[Q1] Signal handler END    — time: 1700000002.00
Caller: AFTER  save — time: 1700000002.00
→ AFTER save printed only after signal finished = SYNCHRONOUS
```

**Q2 — Same Thread:**
```
Caller thread ID              : 140234567890
[Q2] Signal handler thread ID : 140234567890
→ Both thread IDs are identical = SAME THREAD
```

**Q3 — Same Transaction:**
```
[Q3] LogEntry created inside signal for 'q3_test'
MyModel count  : 0   ← rolled back
LogEntry count : 0   ← also rolled back!
→ Both are 0 = they shared the SAME TRANSACTION
```

---

## Topic 2: Custom Classes in Python — Rectangle

```bash
python manage.py shell
```

```python
from rectangle.rectangle import Rectangle, demo

demo()
# OR manually:
rect = Rectangle(10, 5)
for dimension in rect:
    print(dimension)
# Output:
# {'length': 10}
# {'width': 5}
```

---

## Project Structure

```
accuknox_project/
├── manage.py
├── README.md
├── accuknox_project/       ← Django settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── signals_demo/           ← Q1, Q2, Q3
│   ├── models.py           ← MyModel + LogEntry
│   ├── signals.py          ← All 3 signal handlers
│   ├── demos.py            ← Demo runner functions
│   └── apps.py
└── rectangle/              ← Custom class task
    ├── rectangle.py        ← Rectangle class
    └── apps.py
```
