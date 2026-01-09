from datetime import datetime

import pytz


def get_current_time():
    tz = pytz.timezone("Asia/Shanghai")
    current_time = datetime.now(tz)
    return current_time.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + current_time.strftime('%z')[:3] + ':' + current_time.strftime('%z')[3:]
