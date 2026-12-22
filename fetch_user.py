import requests

#store the url
#url = "https://api.github.com/users/octocat"

#ask for username 
username = input("Github username: ")
url = f"https://api.github.com/users/{username}" 

#call the request 
response = requests.get(url)
print(response.status_code)

if response.status_code == 404: 
    print("User not found")
else:
    #print the data with json
    data = response.json() #it turns the reply into Python dictionary
    print("Name: ", data["name"], "public_repos:", data["public_repos"], "followers: ", data["followers"])