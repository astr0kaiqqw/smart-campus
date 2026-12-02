
BOOKINGS = ((60, 90),)

def check(start, duration, now=0, blocked=False, bookings=BOOKINGS):
    if type(start) is not int or type(duration) is not int:
        return False, 'Enter integer minutes.'
    if start <= now:
        return False, 'Start time must be in the future.'
    if duration > 120:
        return False, 'Duration cannot exceed 120 minutes. Enter 1 to 120 minutes.'
    if duration <= 0:
        return False, 'Invalid duration.'
    if blocked:
        return False, 'Room is blocked.'
    if any(start < end and start + duration > begin for begin, end in bookings):
        return False, 'Room is unavailable.'
    return True, 'Room is available.'
