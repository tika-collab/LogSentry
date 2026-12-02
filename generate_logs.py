
import random
from datetime import datetime, timedelta

users = ["admin", "john", "sarah", "mike", "alex"]
ips = [
    "192.168.1.10",
    "192.168.1.11",
    "192.168.1.12",
    "192.168.1.13",
    "192.168.1.14"
]

start_time = datetime(2026, 12, 2, 9, 0, 0)

with open("sample_auth.log", "w") as file:

    for i in range(50):

        timestamp = start_time + timedelta(minutes=i)
        username = random.choice(users)
        ip = random.choice(ips)
        status = random.choice(["SUCCESS", "FAILED"])

        log = (
            f"{timestamp.strftime('%Y-%m-%d %H:%M:%S')} "
            f"username={username} "
            f"ip={ip} "
            f"status={status}\n"
        )

        file.write(log)

print("50 sample login records generated!")
