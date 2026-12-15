import os
import sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import exchange_calendars as xc


def session(now, watchdog=False, force=False):
    cal = xc.get_calendar('XNYS')
    day = now.date()
    if watchdog:
        if (now.hour, now.minute) < (17, 12):
            day -= timedelta(days=1)
        return cal.date_to_session(str(day), direction='previous').date()
    return day if force or cal.is_session(str(day)) else None


if __name__ == '__main__':
    watch = '--watch' in sys.argv
    day = session(datetime.now(ZoneInfo('America/New_York')), watch, os.getenv('FORCE') == 'true')
    if watch:
        print(day)
    else:
        print('run=yes' if day else 'run=no')
        print('day=' + str(day or ''))
