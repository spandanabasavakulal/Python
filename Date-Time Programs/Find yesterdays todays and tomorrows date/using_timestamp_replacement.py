from datetime import datetime, timedelta

today = datetime.now()
yesterday = datetime.fromtimestamp(today.timestamp() - 86400)
tomorrow  = datetime.fromtimestamp(today.timestamp() + 86400)

print("Yesterday:", yesterday.strftime('%d-%m-%Y'))
print("Today:", today.strftime('%d-%m-%Y'))
print("Tomorrow:", tomorrow.strftime('%d-%m-%Y'))