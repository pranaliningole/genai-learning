import requests

def fectch_random_user_freeapi():
    url = "https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/randomusers/13"
    respone = requests.get(url)
    data = respone.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        user_name = user_data["login"]["username"]
        country = user_data["location"]["country"]
        return user_name, country
    else:
        raise Exception("Failed to fetch user data")

def main():
    try:
       username, country =  fectch_random_user_freeapi()
       print(f"Username : {username} \nCountry: {country}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()