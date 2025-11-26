import requests
from bs4 import BeautifulSoup
import csv
import time
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; Projeto_ipog/1.0; +https://github.com)"
}

def obter_html(url):
    resposta = requests.get(url, headers=HEADERS, timeout=10)
    resposta.raise_for_status()
    return resposta.text

def extrair_produtos(html, url_atual):
    soup = BeautifulSoup(html, "html.parser")
    produtos_html = soup.find_all("article", class_="product_pod")

    produtos = []

    for produto in produtos_html:
        h3 = produto.find("h3")
        a = h3.find("a")
        titulo = a.get("title").strip()
        link_relativo = a.get("href")
        link_produto = urljoin(url_atual, link_relativo)

        preco_tag = produto.find("p", class_="price_color")
        preco = preco_tag.get_text(strip=True) if preco_tag else ""

        disp_tag = produto.find("p", class_="instock availability")
        disponibilidade = disp_tag.get_text(strip=True) if disp_tag else ""

        rating_tag = produto.find("p", class_="star-rating")
        rating = ""
        if rating_tag:
            classes = rating_tag.get("class", [])
            rating_classes = [c for c in classes if c != "star-rating"]
            rating = rating_classes[0] if rating_classes else ""

        produtos.append({
            "titulo": titulo,
            "preco": preco,
            "disponibilidade": disponibilidade,
            "rating": rating,
            "link": link_produto
        })

    return produtos

def obter_link_proxima_pagina(html, url_atual):
    soup = BeautifulSoup(html, "html.parser")
    next_li = soup.find("li", class_="next")
    if next_li:
        a = next_li.find("a")
        link_relativo = a.get("href")
        proxima_url = urljoin(url_atual, link_relativo)
        return proxima_url
    return None

def coletar_todos_produtos(url_inicial):
    url_atual = url_inicial
    todos_produtos = []
    pagina = 1

    while url_atual:
        print(f"Coletando dados da página: {url_atual}")
        html = obter_html(url_atual)

        produtos = extrair_produtos(html, url_atual)
        todos_produtos.extend(produtos)

        print(f"Página {pagina}: {len(produtos)} produtos encontrados.")

        url_atual = obter_link_proxima_pagina(html, url_atual)
        pagina += 1
        time.sleep(1)

    return todos_produtos

def salvar_em_csv(nome_arquivo, dados):
    campos = ["titulo", "preco", "disponibilidade", "rating", "link"]

    with open(nome_arquivo, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=campos, delimiter=";")
        writer.writeheader()
        for item in dados:
            writer.writerow(item)

def main():
    produtos = coletar_todos_produtos(BASE_URL)
    salvar_em_csv("dados/produtos.csv", produtos)
    print("Coleta finalizada. Arquivo salvo em dados/produtos.csv")

if __name__ == "__main__":
    main()
