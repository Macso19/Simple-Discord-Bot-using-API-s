#import the necessary libraries
import discord
import requests
import json

# define intents before creating the client super important for the bot to function!
intents = discord.Intents.default()
intents.message_content = True

def get_meme(): #get an api image with the url
  try:
    url = "https://api.waifu.pics/sfw/waifu"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    return data.get("url")  # return the image url from the json, if you see the api response it got only url inside so you get that!
  except Exception as e:
    print("Error fetching image:", e) #if there is an error print it
    return None
  
def get_factDog(): #get an api string
  try:
    url = "https://dogapi.dog/api/v2/facts" #get the api url
    resp = requests.get(url, timeout=10) #with the import requests get the url with a timeout of 10 seconds if it takes longer it shuts off
    resp.raise_for_status() # raise an error for bad responses
    data = resp.json() #stores the json response in variable data
    print(data)
    json.dump(data, open("factDog.json", "w"), indent=4)  # save to fact.json for inspection
    return data["data"][0]["attributes"]["body"]  # return the fact
  except Exception as e:
    print("Error fetching image:", e)
    return None

def get_factCat(): #get an api string
  try:
    url = "https://meowfacts.herokuapp.com/"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    print(data)
    json.dump(data, open("factCat.json", "w"), indent=4)  # save to fact.json for inspection
    return data["data"][0]  # return the fact this goes in order because of the api structure so see documentation!
  except Exception as e:
    print("Error fetching image:", e)
    return None
  
   
class MyClient(discord.Client): #create discord class super important!
  async def on_ready(self): #when the bot is ready
    print('Logged on as {0}!'.format(self.user)) #print the bot username, so it works

  async def on_message(self, message): #the bot can't respond to itself
    if message.author == self.user:
      return
    if message.content.startswith('$miguel'): #if the message starts with $miguel you get a weird pic LOL
      meme = get_meme()
      if meme:
        await message.channel.send(meme) #always use await to send the message to the server
      else:
        await message.channel.send("Couldn't fetch a meme right now.")
    if message.content.startswith('$fact dog'): #if the message starts with $fact dog you get a dog fact
      fact = get_factDog()
      if fact:
        await message.channel.send(fact)
      else:
        await message.channel.send("Couldn't fetch a fact right now.")

    if message.content.startswith('$fact cat'): #if the message starts with $fact cat you get a cat fact
      fact = get_factCat()
      if fact:
        await message.channel.send(fact)
      else:
        await message.channel.send("Couldn't fetch a fact right now.")

#to test the functions so you know from the start if they work or not
get_factDog()
get_factCat()
get_meme() #this one is an image so you cant see it in console but if there is no error its working

client = MyClient(intents=intents) #create the client instance
client.run('TOKEN') # replace with your own token


