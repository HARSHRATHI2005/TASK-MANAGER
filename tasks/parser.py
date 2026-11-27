
import re
from datetime import timedelta
from dateutil.relativedelta import relativedelta


def parse_task_text(text, today):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Task text cannot be empty.")

    original = text.strip()
    lower = original.lower()

    due_date = None

    if "tomorrow" in lower:
        due_date = today + timedelta(days=1)
    elif "today" in lower:
        due_date = today
    elif "next week" in lower:
        due_date = today + timedelta(days=7)

    match = re.search(
        r'\b(?:on|by)\s+(\d{1,2})\s+(?:of\s+)?(?:every\s+month)?',
        lower
    )

    if match and "every month" in lower:
        day = int(match.group(1))
        from datetime import date
        last_day = (today.replace(day=28) + timedelta(days=4))
        last_day = (last_day - timedelta(days=last_day.day)).day

        if day < 1 or day > 31:
            raise ValueError("Invalid day of month.")

        due_date = date(
            today.year,
            today.month,
            min(day, last_day)
        )

    if due_date is None:
        date_match = re.search(
            r'\b(\d{4}-\d{2}-\d{2})\b',
            lower
        )
        if date_match:
            from datetime import date
            due_date = date.fromisoformat(date_match.group(1))

    priority = "medium"

    if "urgent" in lower or "high priority" in lower:
        priority = "high"
    elif "low priority" in lower:
        priority = "low"

    title = original

    title = re.sub(
        r'\b(remind me to|remember to|create a task to)\s*',
        '',
        title,
        flags=re.IGNORECASE
    )

    title = re.sub(
        r'\b(today|tomorrow|next week)\b',
        '',
        title,
        flags=re.IGNORECASE
    )

    title = re.sub(
        r'\b(on|by)\s+\d{1,2}\s+(?:of\s+)?(?:every\s+month)?',
        '',
        title,
        flags=re.IGNORECASE
    )

    title = re.sub(
        r'\b\d{4}-\d{2}-\d{2}\b',
        '',
        title
    )

    title = re.sub(
        r'\b(high priority|low priority|urgent)\b',
        '',
        title,
        flags=re.IGNORECASE
    )

    title = title.strip(" .,!?")

    if not title:
        raise ValueError("Could not extract a task title.")

    return {
        "title": title[:200],
        "description": original,
        "priority": priority,
        "due_date": due_date
    }
