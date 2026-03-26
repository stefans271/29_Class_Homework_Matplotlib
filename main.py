import matplotlib.pyplot as plt
# importujemo matplotlib biblioteku  u Pycharm

x=["januar", "februar", "mart", "april",
    "maj", "jun", "jul", "avgust",
    "septembar", "oktobar", "novembar", "decembar"]
y_2024=[7, 23, 41, 5, 18, 50, 32, 8, 27, 14, 36, 9]
y_2025=[17, 22, 35, 1, 19, 40, 9, 27, 14, 3, 31, 12]
#napravi crveni grafikon sa kruznim tackama linearnog grafa
plt.plot(x,y_2024, label="2024",marker="o",color="red")
#napravi zeleni grafikon sa kvadratnim tackama linearnog grafa
plt.plot(x,y_2025, label="2025",marker="s",
         color="green",linestyle="--")

plt.xlabel("Meseci u godini")  #oznaka X-ose
plt.ylabel("Broj ucenika")  #oznaka Y-ose
plt.title("Broj ucenika tokom godine")  #oznaka naslova grafikona
plt.legend()  #upisivanje legende u grafikon
plt.grid(True)  #upisivanje mreze u grafikon
#dodavanje anotacije na nekoj tacki na grafikonu:
plt.annotate("Godisnji odmor",xy=("avgust",8),
xytext=("avgust",18),arrowprops=dict(facecolor="black",shrink=0.25))
#dodavanje neke tacke na grafikonu:
plt.scatter("avgust",8,s=100,zorder=5,color="black")

plt.show()  #prikazi grafikon