from github import Github
from github import Auth
import sys
from datetime import datetime, timedelta, timezone

token = sys.argv[1]
date_override = None
if len(sys.argv) >= 3:
   date_override = sys.argv[2]
   date_override = datetime.fromisoformat(date_override)
   date_override = date_override.replace(tzinfo=timezone.utc)

auth = Auth.Token(token)

g = Github(auth=auth)

# Github Enterprise with custom hostname
g = Github(base_url="https://github.iu.edu/api/v3", auth=auth)

# enumerate pull requests
org = g.get_organization("Eagle-10")
repo = org.get_repo("565-Marketplace-Eagle10")
pulls = repo.get_pulls(state="closed")

# get date of restriction
date_after = date_override
if date_override == None:
   today = datetime.today()
   date_after = today - timedelta(days=today.weekday())
   date_after = date_after.replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=timezone.utc)

total_count = pulls.totalCount
follow_up_commits = 0
for pr in pulls:
   create_date = pr.created_at
   if create_date < date_after or pr.merged == False:
      total_count -= 1
      continue
   
   # for each commit, check against the pr date
   commits = pr.get_commits()
   for commit in commits:
      if commit.commit.author.date > create_date:
         follow_up_commits += 1

if total_count == 0:
   print("0.0")
else:
   print(follow_up_commits/total_count)

# To close connections after use
g.close()