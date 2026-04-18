from datetime import date, timedelta

def generate_plan(subjects, days, hours):
    subjects = [s.strip() for s in subjects.split(",")]
    start_date = date.today()

    plan = []
    task_counter = 1

    for d in range(days):
        current_date = str(start_date + timedelta(days=d))

        for h in range(hours):
            subject = subjects[(task_counter - 1) % len(subjects)]

            plan.append({
                "task": f"Day {task_counter}",
                "subject": subject,
                "done": 0,
                "date": current_date
            })

            task_counter += 1

    return plan


def adjust_plan(tasks):
    today = str(date.today())

    new_tasks = []

    for t in tasks:
        if t["done"] == 0:
            new_tasks.append({
                "task": t["task"],
                "subject": t["subject"],  # IMPORTANT
                "done": 0,
                "date": today
            })

    return new_tasks