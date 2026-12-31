import datetime


def get_time_display(seconds):
    duration_str = ''
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60

    if hours > 0:
        duration_str += str(seconds // 3600) + ':'
        if minutes < 10:
            duration_str += '0'

    return duration_str + str(minutes) + ':%02d' % (seconds % 60)


SUPPORTED_PERIODS = ['1W', '1M', '3M', '6M', '1Y', '2Y', '5Y', 'ALL']

def get_period_start_datetime(period):
    now = datetime.datetime.now()
    if period not in SUPPORTED_PERIODS:
        return None

    if period == 'ALL':
        return None

    count = int(period[0])
    unit = period[1]

    start_year = None
    start_month = None
    start_day = None

    if unit == 'Y':
        start_year = now.year - count
        start_month = now.month
        start_day = now.day
    elif unit == 'M':
        if now.month - count < 1:
            start_year = now.year - 1
            start_month = (now.month - count) % 12
            if start_month == 0:
                start_month = 12
        else:
            start_year = now.year
            start_month = now.month - count
        start_day = now.day
    elif unit == 'W':
        week_ago = now - datetime.timedelta(days=7 * count)
        start_year, start_month, start_day = week_ago.year, week_ago.month, week_ago.day

    if start_year and start_month and start_day:
        start_month_last_day = get_last_day_of_the_month(start_year, start_month, start_day)

        if start_day > start_month_last_day:
            start_day = start_month_last_day
        return datetime.datetime(start_year, start_month, start_day)

    return None


def get_last_day_of_the_month(year, month, day):
    next_month = month + 1
    next_month_year = year
    if next_month > 12:
        next_month = 1
        next_month_year = year + 1
    return (datetime.date(next_month_year, next_month, 1) - datetime.timedelta(days=1)).day
