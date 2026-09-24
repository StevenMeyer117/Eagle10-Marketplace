from github import Github
from github import Auth
import sys

token = sys.argv[1]

auth = Auth.Token(token)

g = Github(auth=auth)

# Github Enterprise with custom hostname
g = Github(base_url="https://github.iu.edu/api/v3", auth=auth)

# enumerate pull requests
org = g.get_organization("Eagle-10")

print(org)

repo = org.get_repo("565-Marketplace-Eagle10")

print(repo)

pulls = repo.get_pulls(state="closed")
print(pulls.totalCount)
for pr in pulls:
   print(f"PR: {pr.number}, {pr.created_at}")
   
   # for each commit, check against the pr date
   
   commits = pr.get_commits()
   for commit in commits:
      print(f"Commit: {commit.sha}, {commit.commit.author.date}")
   
   print()
   
# To close connections after use
g.close()