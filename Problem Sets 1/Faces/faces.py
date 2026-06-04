def convert(emoticons):
    emoticons = emoticons.replace(":)", "🙂").replace(":(", "🙁")
    return emoticons
    
def main():
   emoticons = input("Hi")
   result = convert(emoticons)
   print(result)
main()
