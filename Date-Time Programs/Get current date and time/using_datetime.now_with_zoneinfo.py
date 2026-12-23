from datetime import datetime
from zoneinfo import ZoneInfo
t = datetime.now(tz=ZoneInfo("UTC"))
print(t)