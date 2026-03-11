import requests
from bs4 import BeautifulSoup

#URL do arquivo a ser interpetado
url = "https://www.nasdaq.com/newsroom/nasdaq-extends-over-decade-listings-leadership-us-ipo-market-rebounds"

#Cabeçalhos a serem informados (alguns sites podem barrar o acesso por suspeitarem da requisição ser feita por um bot)
headers = {"User-Agent": "Mozilla/5.0"}

#Resposta obtida ao realizar a consulta do artigo no site via HTTP GET da biblioteca requests
response = requests.get(url, headers=headers)

#Conteúdo da resposta em unicode (código interpretável pela máquina)
html = response.text

#Criação de um objeto BeautifulSoup que facilita o recolhimento de informações de páginas web
soup = BeautifulSoup(response.text, "html.parser")

#Recuperação do conteúdo do arquivo, buscando pela div HTML que o contém
article_body = soup.find("div", class_="jupiter22-c-text-passage jupiter22-c-text-passage--sm")

#Agrupamento dos parágrafos do artigo
paragraphs = article_body.find_all("p")

#Encorpamento do texto
text = "\n".join(p.get_text() for p in paragraphs)

print(text)