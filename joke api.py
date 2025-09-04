import requests
def getrandomjokes():
    #url="https://official-jokes-api.appspot.com/random_joke"
    url="https://official-joke-api.appspot.com/random_joke"
    response=requests.get(url)
    if response.status_code==200:
        print("full JSON response", response.json())
        joke_data=response.json()
        return f"{joke_data['setup']}{joke_data['punchline']}"
    else:
        return "Sorry, failed to retrieve jokes from our api :("
def main():
    while True:
        user_input=input("Please enter to continue with jokes or type q to exit :)")
        if user_input in ("q", "exit"):
            print("bye byeeeeeeeeeeę")
            break
        joke=getrandomjokes()
        print(joke)

if __name__=="__main__":
    main()