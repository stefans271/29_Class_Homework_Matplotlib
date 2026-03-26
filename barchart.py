import matplotlib.pyplot as plt
# importujemo matplotlib biblioteku  u Pycharm

x=["januar", "februar", "mart", "april",
    "maj", "jun", "jul", "avgust",
    "septembar", "oktobar", "novembar", "decembar"]
y_2024=[7, 23, 41, 5, 18, 50, 32, 8, 27, 14, 36, 9]
y_2025=[17, 22, 35, 1, 19, 40, 9, 27, 14, 3, 31, 12]

plt.bar(x,y_2024, label="2024",color="red")
#napravi crveni pravougaoni grafikon-kao histogram
plt.bar(x,y_2025, label="2025",color="green",linestyle="--")
#napravi zeleni pravougaoni grafikon sa isprekidanim
#linijamakao histogram
plt.xlabel("Meseci u godini")  #oznaka X-ose
plt.ylabel("Broj ucenika")  #oznaka Y-ose
plt.title("Broj ucenika tokom godine")  #oznaka naslova grafikona
plt.legend()  #upisivanje legende u grafikon
plt.grid(True)  #upisivanje mreze u grafikon

plt.show()  #prikazi grafikon