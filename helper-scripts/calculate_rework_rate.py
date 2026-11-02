from github import Github
from github import Auth
import sys
import getpass
from datetime import datetime, timedelta, timezone

date_override = None
if len(sys.argv) >= 3:
   date_override = sys.argv[2]
   date_override = datetime.fromisoformat(date_override)
   date_override = date_override.replace(tzinfo=timezone.utc)

if len(sys.argv) >= 2:
   token = sys.argv[1]
   auth = Auth.Token(token)
else:
   username = input("Username: ")
   password = getpass.getpass()
   auth = Auth.Login(username, password)
   date_override = input("override: ")
   if date_override == "":
      date_override = None
   else:
      date_override = datetime.fromisoformat(date_override)
      date_override = date_override.replace(tzinfo=timezone.utc)

g = Github(auth=auth)

# Github Enterprise with custom hostname
g = Github(base_url="https://github.iu.edu/api/v3", auth=auth)

# enumerate pull requests
org = g.get_organization("Eagle-10")
repo = org.get_repo("565-Marketplace-Eagle10")
pulls = repo.get_pulls(state="closed")

# get date of restriction
date_after = None
today = datetime.today()
if date_override is not None:
   today = date_override
date_after = today - timedelta(days=7)
date_after = date_after.replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=timezone.utc)
today = today.replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=timezone.utc)

total_count = pulls.totalCount
follow_up_commits = 0
print(date_after)
for pr in pulls:
   create_date = pr.created_at
   if create_date < date_after or pr.merged != True or create_date > today:
      total_count -= 1
      continue
   
   # for each commit, check against the pr date
   commits = pr.get_commits()
   print(commits.totalCount, "=>", end="")
   for commit in commits:
      if commit.commit.author.date >= create_date:
         follow_up_commits += 1
         print("+1", end="")
   print()

if total_count == 0:
   print("0.0")
else:
   print(follow_up_commits/total_count)

# To close connections after use
g.close()