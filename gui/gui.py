from matplotlib.widgets import RadioButtons, Slider
import matplotlib.pyplot as plt
import numpy as np


def iniciar_gui(datos):
  def graficar_1(ax):  # Balance Masas
    masas = datos["masas"]

    etiquetas = ["Propelente $m_1$", "Propelente $m_2$", "Propelente $m_3$"]
    colores = ["steelblue", "darkorange", "seagreen"]

    barras = ax.bar(
        etiquetas, masas, color=colores, edgecolor="black", alpha=0.85, width=0.45
    )
    ax.bar_label(
        barras, fmt="%.1f kg", padding=4, fontweight="bold", fontsize=10
    )  # Etiquetas barras
    ax.set_title("1. Balance de masas de propelente")
    ax.set_ylabel("Masa [kg]")
    ax.set_ylim(0, max(masas) * 1.2)  # Un poco de margen
    ax.grid(True, axis="y", alpha=0.3)

  def graficar_2(ax):  # Calibración del sensor de presión dinámica
    V_sensor = datos["V_sensor"]
    P_sensor = datos["P_sensor"]
    pendiente = datos["pendiente"]
    ordenada = datos["ordenada"]

    v_linea = np.linspace(V_sensor.min(), V_sensor.max(), 100)
    p_linea = pendiente * v_linea + ordenada

    ax.scatter(
        V_sensor, P_sensor, color="steelblue", s=45, label="Datos de calibración"
    )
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
    t_vuelo = datos["t_vuelo"]
    altura = datos["altura"]

    ax.plot(t_vuelo, altura, color="steelblue", linewidth=2, label="Altitud $h(t)$")

    ax.set_title("3. Reconstrucción de la trayectoria")
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Altitud [m]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")

  def graficar_4(ax):  # Estimación de densidad atmosférica
    res = datos["densidad"]
    t = res["t"]
    rho = res["rho"]
    t_sal = res["t_sal"]

    ax.plot(t, rho, color="steelblue", linewidth=2, label=r"Densidad $\rho(t)$")

    if t_sal is not None:
      ax.axvline(
          t_sal,
          color="crimson",
          linestyle="--",
          linewidth=1.5,
          label=f"Fin tabla ($h > 30$ km): $t = {t_sal:.1f}$ s",
      )

    ax.set_title("4. Estimación de densidad atmosférica")
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Densidad [kg/m$^3$]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper right")

  def graficar_5(ax):  # Aceleración estructural
    res = datos["aceleracion"]
    t = res["t"]
    a = res["a"]
    a_exacta = res["a_exacta"]
    i_max = res["i_max"]
    g0 = res["g0"]

    ax.plot(t, a, color="steelblue", linewidth=2, label="Diferencias finitas")
    ax.plot(
        t,
        a_exacta,
        color="black",
        linestyle="--",
        linewidth=1.2,
        label="Derivada exacta",
    )
    ax.plot(
        t[i_max],
        a[i_max],
        "ro",
        markersize=7,
        label=f"Máx: {a[i_max]:.2f} m/s$^2$ ({a[i_max] / g0:.2f} g)",
    )

    ax.set_title("5. Aceleración estructural")
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Aceleración [m/s$^2$]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")


  def graficar_6(ax, v_objetivo):  # Instante critico
    t_crit = datos["resolver_instante_critico"](v_objetivo)
    t = np.linspace(0, 100, 200)
    v_t = datos["funcion_velocidad"](t)

    # Dibujamos la grafica de la velocidad
    ax.plot(t, v_t, label="Velocidad $v(t)$", color="steelblue", linewidth=2)
    ax.axhline(
        v_objetivo,
        color="gray",
        linestyle="--",
        label=f"$v_{{objetivo}} = {v_objetivo}$ m/s",
    )

    # Marcamos el punto exacto de la solución (t_crit, v_objetivo)
    ax.plot(t_crit, v_objetivo, "ro", markersize=8)
    ax.axvline(t_crit, color="red", linestyle=":", alpha=0.7)

    # Etiqueta con el resultado
    ax.annotate(
        f"t_crit = {t_crit:.2f} s",  # El .2f es que se coja 2 decimales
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
      graficar_6,
  ]

  ETIQUETAS = [
      "1. Balance de masas \n de propelente",
      "2. Calibracion del sensor \n de presion dinamica",
      "3. Reconstruccion de \n la trayectoria",
      "4. Estimacion de la \n densidad atmosferica",
      "5. Calculo de  \n aceleracion estructural",
      "6. Instante critico \n del vuelo",
  ]

  fig = plt.figure(figsize=(14, 8))

  ax_grafica = fig.add_axes([0.30, 0.20, 0.65, 0.70])
  ax_radio = fig.add_axes([0.03, 0.40, 0.18, 0.40])
  ax_slider = fig.add_axes([0.38, 0.07, 0.50, 0.04])

  radio = RadioButtons(ax_radio, ETIQUETAS)

  slider = Slider(
      ax_slider, "v_objetivo [m/s]", 300, 1000, valinit=340, valstep=1
  )

  ax_slider.set_visible(False)

  def actualizar(_=None):
    # Limpia el eje y llama a la funcion del boton elegido

    indice = ETIQUETAS.index(radio.value_selected)

    ax_grafica.clear()

    if indice == 5:  # caso epsecial para el slider
      ax_slider.set_visible(True)
      graficar_6(ax_grafica, slider.val)

    else:
      ax_slider.set_visible(False)
      FUNCIONES[indice](ax_grafica)

    fig.canvas.draw_idle()

  radio.on_clicked(actualizar)
  slider.on_changed(actualizar)
  actualizar([ETIQUETAS[0]])  # Para arreglar lo de que no sale a la primera
  plt.show()