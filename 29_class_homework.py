import matplotlib.pyplot as plt
# importujemo matplotlib biblioteku  u Pycharm

x=["ponedeljak", "utorak", "sreda", "cetvrtak",
    "petak", "subota", "nedelja"]
y=[7, 23, 41, 5, 18, 32, 8]

#maksimalna temperatura:
max_t=max(y)
max_index=y.index(max_t)
#print(max_t)
#print(max_index)

#napravi crveni grafikon sa kruznim tackama linearnog grafa
plt.plot(x,y, label="daily temperature",marker="o",color="red")

plt.xlabel("Dani u nedelji")  #oznaka X-ose
plt.ylabel("Temperature")  #oznaka Y-ose
plt.title("Dnevna temperatura")  #oznaka naslova grafikona
plt.legend()  #upisivanje legende u grafikon
plt.grid(True)  #upisivanje mreze u grafikon

#dodavanje anotacije na nekoj tacki na grafikonu:
plt.annotate("Najtopliji dan",xy=(x[max_index],max_t),
             xytext=(x[max_index],35),zorder=5,
             arrowprops=dict(facecolor="black",shrink=0.2))
#dodavanje tacke na grafikonu:
plt.scatter(x[max_index],max_t,s=10,zorder=5,color="black")

plt.show()  #prikazi grafikon