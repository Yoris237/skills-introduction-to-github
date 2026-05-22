from bs4 import BeautifulSoup

# Simule le HTML qu'on récupérerait d'un vrai site
HTML_EXEMPLE = """
<html>
<body>
  <div class="quote">
    <span class="text">"La vie est belle."</span>
    <small class="author">Albert Camus</small>
    <a class="tag">philosophie</a>
    <a class="tag">vie</a>
  </div>
  <div class="quote">
    <span class="text">"L'imagination est plus importante que le savoir."</span>
    <small class="author">Albert Einstein</small>
    <a class="tag">science</a>
    <a class="tag">créativité</a>
  </div>
  <div class="quote">
    <span class="text">"Le succès c'est d'aller d'échec en échec sans perdre son enthousiasme."</span>
    <small class="author">Winston Churchill</small>
    <a class="tag">motivation</a>
    <a class="tag">succès</a>
  </div>
</body>
</html>
"""

def scraper_citations(html):
    soup = BeautifulSoup(html, "html.parser")
    citations = []
    for quote in soup.find_all("div", class_="quote"):
        texte = quote.find("span", class_="text").text
        auteur = quote.find("small", class_="author").text
        tags = [tag.text for tag in quote.find_all("a", class_="tag")]
        citations.append({"texte": texte, "auteur": auteur, "tags": tags})
    return citations

if __name__ == "__main__":
    # Sur un vrai site : html = requests.get("https://...").text
    citations = scraper_citations(HTML_EXEMPLE)
    print(f"{len(citations)} citations trouvées :\n")
    for c in citations:
        print(f"{c['texte']}")
        print(f"  — {c['auteur']}")
        print(f"  Tags : {', '.join(c['tags'])}")
        print()
