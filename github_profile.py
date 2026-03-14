import requests

username = input("Enter GitHub username: ")

url = f"https://api.github.com/users/{username}"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    name = data["name"]
    repos = data["public_repos"]
    followers = data["followers"]
    following = data["following"]
    created = data["created_at"]

    print("\nGitHub Profile Info")
    print("---------------------")
    print(f"Name: {name}")
    print(f"Public Repos: {repos}")
    print(f"Followers: {followers}")
    print(f"Following: {following}")
    print(f"Account Created: {created}")

else:
    print("User not found.")