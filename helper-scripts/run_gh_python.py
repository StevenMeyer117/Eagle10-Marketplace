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
   print("---")
   print(pr.number)
   print(pr.created_at)
   
   commits = pr.get_commits()
   for commit in commits:
      print("---")
      print(commit.commit.timestamp)
      print(commit.commit.author.date)
   
# To close connections after use
g.close()