import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

# 10 anos x 12 meses
temperaturas = np.random.rand(10, 12) * 10 + 20

fig, ax = plt.subplots()

def animate(i):
    ax.clear()

    # Dados dos 12 meses do ano i
    ax.plot(temperaturas[i, :], marker='o')

    ax.set_title(f'Temperatura Mensal - Ano {i+1}')
    ax.set_xlabel('Mês')
    ax.set_ylabel('Temperatura (°C)')
    ax.set_ylim(20, 30)

ani = animation.FuncAnimation(
    fig,
    animate,
    frames=10,
    interval=1000,
    repeat=True
)

plt.show()


