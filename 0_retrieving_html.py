import requests

#import time

#from fake_useragent import UserAgent
url = "https://www.flipkart.com/home-furnishing/bed-linen-blankets/blankets/pr?sid=jra%2Cknw%2Cllw&marketplace=FLIPKART&p%5B%5D=facets.rating%255B%255D%3D3%25E2%2598%2585%2B%2526%2Babove&p%5B%5D=facets.type%255B%255D%3DElectric%2BBlanket&p%5B%5D=facets.price_range.from%3D559&p%5B%5D=facets.price_range.to%3DMax&BU=Home"

#session = requests.Session()

#headers = {
   #'User-Agent':UserAgent().random,
   #'Accept-language':'en-US,en;q=0.9',
   #'Accept-Encoding':'gzip,deflate,br',
   #'Connection':'keep-alive',
   #'Referer':'https://www.google.com'}

#time.sleep(2)

r = requests.get(url)
print(r.text)

with open("file.html","w") as f:
    f.write(r.text)