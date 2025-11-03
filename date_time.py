import datetime as dt

now = dt.datetime.now()
# print(type(now))
# print(now.hour)
# print(now.minute)
# print(now.day)
# print(now.time())

mydt = dt.datetime(2025, 12, 12, 12, 00)

# print(mydt)

# print(now.strftime('%d-%b-%Y %I:%M%p'))

# 12-Dec-2025 12:00pm

"""
| Code | Meaning                        | Example      |
| ---- | ------------------------------ | ------------ |
| `%Y` | Year (4 digits)                | `2025`       |
| `%y` | Year (2 digits)                | `25`         |
| `%m` | Month (01 to 12)               | `05`         |
| `%B` | Full month name                | `May`        |
| `%b` | Abbreviated month name         | `May`        |
| `%d` | Day of the month (01 to 31)    | `10`         |
| `%H` | Hour (00 to 23)                | `14`         |
| `%I` | Hour (01 to 12)                | `02`         |
| `%p` | AM/PM                          | `PM`         |
| `%M` | Minute (00 to 59)              | `45`         |
| `%S` | Second (00 to 59)              | `09`         |
| `%f` | Microsecond (000000 to 999999) | `123456`     |
| `%z` | UTC offset                     | `+0200`      |
| `%Z` | Time zone name                 | `UTC`, `PST` |
| `%A` | Full weekday name              | `Saturday`   |
| `%a` | Abbreviated weekday name       | `Sat`        |
| `%j` | Day of the year (001 to 366)   | `130`        |
| `%W` | Week number                    |              |

"""


val = '25-Dec-2025 12:00pm'

dt_obj = dt.datetime.strptime(val, '%d-%b-%Y %I:%M%p')
# print(dt_obj.year)


# print(dt_obj - now)

# print(dt.timedelta(days=5))

# print(now + dt.timedelta(days=5))

