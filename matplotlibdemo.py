import matplotlib.pyplot as plt
plants = ["Tomato", "Brinjal", "Chilli", "Okra"]
temperature = [30, 32, 29, 31]
plt.plot(plants,temperature)

plt.title('plants vs temperature')
plt.xlabel('plants')
plt.ylabel("temp C")
plt.show()
plt.bar(plants,temperature)
plt.title('plants vs temperature')
plt.xlabel('plants')
plt.ylabel("temp C")
plt.show()


temperature = [28, 29, 30, 31, 32]
humidity = [80, 75, 70, 68, 65]
plt.scatter(temperature,humidity)
plt.title("temp vs humidity")
plt.xlabel("temp")
plt.ylabel("humidity")
plt.show()
