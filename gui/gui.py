import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import RadioButtons, Slider
from physics.instante_critico import resolver_instante_critico, funcion_velocidad
# from physics.aceleracion_estructural import 
from physics.sensor_presion import calibracion_sensor
# from physics.densidad_atmosferica import
from physics.balance_masas import resolver_balance_masas
from physics.trayectoria import calcular_altura
from physics.datos import P_sensor, V_sensor, t_vuelo, v_vuelo

def graficar_1(ax): #Balance Masas
    masas = resolver_balance_masas()["x"]
    
    etiquetas = ["Propelente $m_1$", "Propelente $m_2$", "Propelente $m_3$"]
    colores = ["steelblue", "darkorange", "seagreen"]
    
    barras = ax.bar(etiquetas, masas, color=colores, edgecolor="black", alpha=0.85, width=0.45)
    ax.bar_label(barras, fmt="%.1f kg", padding=4, fontweight="bold", fontsize=10) #Etiquetas barras
    ax.set_title("1. Balance de masas de propelente")
    ax.set_ylabel("Masa [kg]")
    ax.set_ylim(0, max(masas) * 1.2) #Un poco de margen 
    ax.grid(True, axis="y", alpha=0.3)


def graficar_2(ax):  # Calibración del sensor de presión dinámica
    pendiente, ordenada = calibracion_sensor(V_sensor, P_sensor)

    v_linea = np.linspace(V_sensor.min(), V_sensor.max(), 100)
    p_linea = pendiente * v_linea + ordenada

    ax.scatter(V_sensor, P_sensor, color="steelblue", s=45, label="Datos de calibración")
    ax.plot(
        v_linea,
        p_linea,
        color="crimson",
        linewidth=2,
        label=f"$P(V) = {pendiente:.2f}V + {ordenada:.2f}$",
    )

    ax.set_title("2. Calibración del sensor de presión dinámica")
    ax.set_xlabel("Voltaje [V]")
    ax.set_ylabel("Presión [kPa]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")



def graficar_3(ax):  # Reconstrucción de la trayectoria
    altura = calcular_altura(t_vuelo)

    ax.plot(t_vuelo, altura, color="steelblue", linewidth=2, label="Altitud $h(t)$")
    
    ax.set_title("3. Reconstrucción de la trayectoria")
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Altitud [m]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")


def graficar_4(ax):
    pass


def graficar_5(ax):
    pass

def graficar_6(ax, v_objetivo): #Instante critico
  t_crit = resolver_instante_critico(v_objetivo)
  t = np.linspace(0, 100, 200)
  v_t = funcion_velocidad(t)

  #Dibujamos la grafica de la velocidad
  ax.plot(t, v_t, label="Velocidad $v(t)$", color="steelblue", linewidth=2)
  ax.axhline(
      v_objetivo,
      color="gray",
      linestyle="--",
      label=f"$v_{{objetivo}} = {v_objetivo}$ m/s",
  )

  #Marcamos el punto exacto de la solución (t_crit, v_objetivo)
  ax.plot(t_crit, v_objetivo, "ro", markersize=8)
  ax.axvline(t_crit, color="red", linestyle=":", alpha=0.7)

  #Etiqueta con el resultado
  ax.annotate(
      f"t_crit = {t_crit:.2f} s", #El .2f es que se coja 2 decimales
      xy=(t_crit, v_objetivo),
      xytext=(15, -20),
      textcoords="offset points",
      bbox=dict(boxstyle="round,pad=0.4", fc="lightyellow", ec="red", lw=1),
      arrowprops=dict(arrowstyle="->", color="red"),
  )

  ax.set_title("6. Instante crítico del vuelo ")
  ax.set_xlabel("Tiempo [s]")
  ax.set_ylabel("Velocidad [m/s]")
  ax.grid(True, alpha=0.3)
  ax.legend(loc="upper left")



FUNCIONES = [
    graficar_1,
    graficar_2,
    graficar_3,
    graficar_4,
    graficar_5,
    graficar_6
]

ETIQUETAS = [
    "1. Balance de masas \n de propelente",
    "2. Calibracion del sensor \n de presion dinamica",
    "3. Reconstruccion de \n la trayectoria",
    "4. Estimacion de la \n densidad atmosferica",
    "5. Calculo de  \n aceleracion estructural",
    "6. Instante critico \n del vuelo"
]



fig = plt.figure(figsize=(14, 8))

ax_grafica = fig.add_axes([0.30, 0.20, 0.65, 0.70])
ax_radio = fig.add_axes([0.03, 0.40, 0.18, 0.40])
ax_slider = fig.add_axes([0.38, 0.07, 0.50, 0.04])

radio = RadioButtons(ax_radio, ETIQUETAS)

slider = Slider(
    ax_slider,
    "v_objetivo [m/s]",
    300,
    1000,
    valinit=340,
    valstep=1
)

ax_slider.set_visible(False)


def actualizar(_=None):
    #Limpia el eje y llama a la funcion del boton elegido

    indice = ETIQUETAS.index(radio.value_selected)

    ax_grafica.clear()

    if indice == 5: #caso epsecial para el slider
        ax_slider.set_visible(True)
        graficar_6(ax_grafica, slider.val)

    else:
        ax_slider.set_visible(False)
        FUNCIONES[indice](ax_grafica)

    fig.canvas.draw_idle()


radio.on_clicked(actualizar)
slider.on_changed(actualizar)
actualizar([ETIQUETAS[0]]) #Para arreglar lo de que no sale a la primera
plt.show()

def main():
    a = calcular_aceleracion(t_vuelo, v_vuelo)
    a_exacta = aceleracion_analitica(t_vuelo)
    error = np.abs(a - a_exacta)

    i_max = np.argmax(a)
    print(f"Aceleración máxima: {a[i_max]:.2f} m/s^2 ({a[i_max] / G0:.2f} g) "
          f"en t = {t_vuelo[i_max]:.0f} s.")
    print("Es el instante de máxima pendiente de la curva de velocidad; "
          "las cargas estructurales sobre la carga de pago son máximas ahí.")
    print(f"Aceleración inicial: {a[0]:.3f} m/s^2 y final: {a[-1]:.3f} m/s^2 "
          "(el cohete casi no acelera al principio ni al final de la curva).")
    print(f"Error máximo respecto a la derivada exacta: {error.max():.4f} m/s^2 "
          f"(interior: {error[1:-1].max():.4f}, extremos: "
          f"{max(error[0], error[-1]):.4f}).")
    print("El error es mayor en los extremos porque allí se usa un esquema de "
          "orden 1 en lugar del central de orden 2.")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    ax1.plot(t_vuelo, a, label="Diferencias finitas")
    ax1.plot(t_vuelo, a_exacta, "k--", lw=0.8, label="Derivada exacta")
    ax1.plot(t_vuelo[i_max], a[i_max], "ro")
    ax1.annotate(f"{a[i_max]:.2f} m/s$^2$ ({a[i_max] / G0:.2f} g)",
                 (t_vuelo[i_max], a[i_max]), textcoords="offset points",
                 xytext=(10, -15))
    ax1.set_xlabel("t [s]")
    ax1.set_ylabel("Aceleración [m/s$^2$]")
    ax1.set_title("Aceleración axial")
    ax1.grid(True)
    ax1.legend()

    ax2.semilogy(t_vuelo, error + 1e-16)
    ax2.set_xlabel("t [s]")
    ax2.set_ylabel("Error absoluto [m/s$^2$]")
    ax2.set_title("Error frente a la derivada exacta")
    ax2.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
