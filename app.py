from flask import Flask,render_template
import requests
from bs4 import BeautifulSoup

app=Flask(__name__)

def scrape_books():
    url="https://books.toscrape.com/"
    response=requests.get(url)
    soup=BeautifulSoup(response.text,"html.parser")
    books=[]

    for book in soup.select(".product_pod")[:5]:
        title=book.h3.a['title']
        price=book.select_one(".price_color").text
        books.append({"title":title,"price":price})

    return books

def scrape_quotes():
    url="https://quotes.toscrape.com/"
    response=requests.get(url)
    soup=BeautifulSoup(response.text,"html.parser")

    quotes=[]

    for quote in soup.select(".quote")[:5]:
        text=quote.select_one('.text').text
        author=quote.select_one('.author').text
        quotes.append({'text':text,'author':author})

    return quotes

@app.route('/')
def index():
    books=scrape_books()
    quotes=scrape_quotes()
    return render_template('index.html',books=books,quotes=quotes)

if __name__=='__main__':
    app.run(host='0.0.0.0')