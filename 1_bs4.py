from bs4 import BeautifulSoup




with open("fil.html","r") as f:
    html = f.read()


soup = BeautifulSoup(html, 'html.parser')

#print(soup.prettify())

#print(soup.title)
#print(soup.title.text)
#print(soup.title.parent.name)
#print(soup.p['class'])
# print(soup.a)
#print(soup.find_all('a'))
#print(soup.find(id = "link3"))