import re
from collections import Counter

pattern = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)")

failed = Counter()
failed_users = Counter()

with open("sample.log") as f:
    for line in f:
        match = pattern.search(line)
        if match:
            user, ip = match.groups()
            failed[ip] += 1
            failed_users[user] += 1

for ip, count in failed.most_common():
    if count >= 3:
        print(f"{ip}: {count} failed logins - suspicious")
       
print()
print("Most targeted accounts:")
for user, count in failed_users.most_common():
    print(f"{user}: {count} failed attempts")

