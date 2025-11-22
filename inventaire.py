from article import Article


a1 = Article("A100", "Clé USB 32 Go", 8.50, 120)
a2 = Article("A200", "Clavier mécanique", 45.00, 30)
a3 = Article("A300", "Écran 24 pouces", 129.90, 12)

articles = (a1, a2, a3)

for a in articles:
    print(a)


total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")


a1.approvisionner(10)
