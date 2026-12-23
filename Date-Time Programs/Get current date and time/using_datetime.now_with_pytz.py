from datetime import datetime
from zoneinfo import ZoneInfo

tz = ZoneInfo('Asia/Kolkata')
ct = datetime.now(tz)
print(ct)