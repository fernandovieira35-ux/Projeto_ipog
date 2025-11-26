# Projeto_ipog – Aplicação de Web Scraping em Python

Este projeto foi desenvolvido por **Fernando Vieira** como parte da **Atividade Processual IV – IPOG**, tendo como finalidade a implementação de uma aplicação em Python para realizar Web Scraping de um site de e-commerce, extraindo informações sobre produtos, preços e disponibilidade.

## Objetivos

- Analisar a estrutura HTML do site de e-commerce.
- Implementar o script em Python utilizando requests e BeautifulSoup.
- Extrair informações completas dos produtos.
- Navegar pelas páginas do site através da paginação.
- Salvar os dados coletados no arquivo `dados/produtos.csv`.
- Disponibilizar o código-fonte em um repositório público no GitHub.

## Execução

```bash
pip install -r requirements.txt
python scraper_ecommerce.py
```

## Estrutura

Projeto_ipog/
├── scraper_ecommerce.py
├── requirements.txt
├── README.md
├── .gitignore
└── dados/
