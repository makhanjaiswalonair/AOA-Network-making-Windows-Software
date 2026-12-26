"""Desktop worksheet validation. Dependencies refer to one-based worksheet rows."""


def parse_rows(rows):
    tasks = []
    seen = set()
    for i, (key, name, duration, refs) in enumerate(rows):
        if not any((key, name, duration, refs)):
            continue
        if i != len(tasks):
            raise ValueError(f"Remove the blank row at {len(tasks) + 1}.")
        try:
            key, duration = int(key), int(duration)
            parents = [int(x) - 1 for x in refs.split(",")] if refs else []
        except ValueError:
            raise ValueError(f"Row {i+1} needs integer ID, days and comma-separated row numbers.") from None
        if not name or key in seen or duration < 1:
            raise ValueError(f"Row {i+1} needs a name, unique ID and positive duration.")
        if len(set(parents)) != len(parents) or any(x < 0 or x >= i for x in parents):
            raise ValueError(f"Row {i+1} must reference distinct earlier rows.")
        seen.add(key)
        tasks.append((key, name, duration, parents))
    if not tasks:
        raise ValueError("Enter at least one task.")
    return tasks


def worksheet_rows(data):
    rows = [list(row[:4]) + [None] * max(0, 4 - len(row)) for row in data]
    if rows and rows[0][:3] == ["Task ID", "Task Name", "Duration"]:
        rows.pop(0)
    return rows
