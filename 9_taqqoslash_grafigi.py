import matplotlib.pyplot as plt
import numpy as np

fanlar = ["Matematika", "Fizika", "Ingliz tili", "Informatika"]
kuzgi = [78, 70, 85, 90]
bahorgi = [86, 75, 92, 96]
x = np.arange(len(fanlar))

plt.bar(x - 0.2, kuzgi, 0.4, label="Kuzgi semestr")
plt.bar(x + 0.2, bahorgi, 0.4, label="Bahorgi semestr")
plt.xticks(x, fanlar)
plt.ylabel("Ball")
plt.legend()
plt.title("Semestrlar taqqoslanishi - Qurbonova Iroda")
plt.show()
