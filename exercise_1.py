import requests

ENDPOINT = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

body =  {
    "UCID": "fbm",
    "first_name": "Zara",
    "last_name": "Merchant",
    "github_username": "fbm444",
    "discord_username": "zara_94313",
    "favorite_cartoon": "Garfield",
    "favorite_language": "Java",
    "movie_or_game_or_book": "Game of Thrones",
    "section": "101"
}

try:
    
    post_response = requests.post(ENDPOINT, json=body)

    print("---SENDING DATA---")

    if post_response.status_code == 200:

        print("Submission successful!")
        print("Server response:", post_response.json())

        print("---GETTING DATA---")
        
        req_params = {
            "UCID": body["UCID"],
            "section": body["section"]
        }
        
        get_response = requests.get(ENDPOINT, params=req_params)
        
        if get_response.status_code == 200:
            retrieved_data = get_response.json()
            if retrieved_data: 
                print("Data successfully retrieved:")
                print(retrieved_data)
            else:
                print("Could not find error in database")
        else:
            print(f"Failed to get data. Server returned status code: {get_response.status_code}")

    else:
        print(f"Submission failed. Server returned status code: {post_response.status_code}")
        print("Error details:", post_response.json())

except requests.exceptions.RequestException as e:
    print(f"An error occurred connecting to the API: {e}")
