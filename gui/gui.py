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
    ax.set_ylabel("Masa [kg]")
    ax.set_ylim(0, max(masas) * 1.2)  # Un poco de margen
    ax.grid(True, axis="y", alpha=0.3)
    texto = (
        f"• Masa total: {sum(masas):.1f} kg ($m_1 + m_2 - m_3 = {masas[0] + masas[1] - masas[2]:.1f}$ kg)\n"
        f"• Interpretación: El reparto concentra mayor masa en los tanques\n"
        f"principales ($m_1, m_2$) para mantener el centro de gravedad adelantado."
    )
    ax.text(
        0.98, 0.95, texto,
        transform=ax.transAxes,
        fontsize=8.5,
        verticalalignment="top",
        horizontalalignment="right",
        bbox=dict(boxstyle="round", facecolor="white", edgecolor="steelblue", alpha=0.92),
    )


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

    ax.set_xlabel("Voltaje [V]")
    ax.set_ylabel("Presión [kPa]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")
    texto = (
        f"• Recta: P(V) = {pendiente:.2f}V + {ordenada:.2f}\n"
        f"• Sensibilidad: {pendiente:.2f} kPa/V | Error: {ordenada:.2f} kPa\n"
        f"• Relación lineal precisa entre voltaje y presión dinámica."
    )
    ax.text(
        0.97, 0.06, texto,
        transform=ax.transAxes,
        fontsize=9,
        va="bottom", ha="right",
        bbox=dict(boxstyle="round", facecolor="white", edgecolor="crimson", alpha=0.9)
    )


  def graficar_3(ax):  # Reconstrucción de la trayectoria
    t_vuelo = datos["t_vuelo"]
    altura = datos["altura"]

    ax.plot(t_vuelo, altura, color="steelblue", linewidth=2, label="Altitud $h(t)$")

    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Altitud [m]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")
    texto = (
        f"• Altitud final (t = {t_vuelo[-1]:.0f} s): {altura[-1]:.1f} m ({altura[-1]/1000:.2f} km)\n"
        f"• Altitud media del ascenso: {np.mean(altura)/1000:.2f} km\n"
        f"• Interpretación: El desplazamiento acumulado crece de forma\n"
        f"acelerada tras el encendido, superando la atmósfera densa."
    )
    ax.text(
        0.97, 0.06, texto,
        transform=ax.transAxes,
        fontsize=8.5,
        verticalalignment="bottom",
        horizontalalignment="right",
        bbox=dict(boxstyle="round", facecolor="white", edgecolor="steelblue", alpha=0.92),
    )


  def graficar_4(ax):  # Estimación de densidad atmosférica
    res = datos["densidad"]
    t = res["t"]
    rho = res["rho"]
    t_sal = res["t_sal"]
    t_q = res["t_q"]
    q_max = res["q_max"]

    ax.plot(t, rho, color="steelblue", linewidth=2, label=r"Densidad $\rho(t)$")

    if t_sal is not None:
      ax.axvline(
          t_sal,
          color="crimson",
          linestyle="--",
          linewidth=1.5,
          label=f"Fin tabla ($h > 30$ km): $t = {t_sal:.1f}$ s",
      )
      
      idx_q = np.argmin(np.abs(t - t_q))
      ax.scatter(
          [t_q],
          [rho[idx_q]],
          color="darkorange",
          edgecolor="black",
          zorder=5,
          s=65,
          label=f"Max-Q ($t = {t_q:.1f}$ s)",
      )

      ax.set_title("Apartado 4: Estimación de Densidad Atmosférica (Interpolación 1D)")
      ax.set_xlabel("Tiempo [s]")
      ax.set_ylabel("Densidad [kg/m$^3$]")
      ax.grid(True, alpha=0.3)
      ax.legend(loc="upper right")
      info_sal = f"{t_sal:.1f} s" if t_sal is not None else "N/A"
      texto = (
          f"• $\\rho_0$: {rho[0]:.3f} kg/m³ | Fin tabla: $t = {info_sal}$\n"
          f"• Max-Q: {q_max / 1000:.2f} kPa ($t = {t_q:.1f}$ s)\n"
          f"Interpretación: La densidad cae exponencialmente; el pico\n"
          f"aerodinámico ocurre en la baja atmósfera."
      )
      ax.text(
          0.97,
          0.06,
          texto,
          transform=ax.transAxes,
          fontsize=8.5,
          verticalalignment="bottom",
          horizontalalignment="right",
          bbox=dict(boxstyle="round", facecolor="#f0f4f8", edgecolor="steelblue", alpha=0.92,),
      )
   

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

    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Aceleración [m/s$^2$]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")
    texto = (
        f"• Máximo: {a[i_max]:.2f} m/s$^2$ = {a[i_max]/g0:.2f} g\n"
        f"• Ocurre en t = {t[i_max]:.1f} s\n"
        f"• Interpretación: indica el mayor aumento de carga axial;\n"
        f"es el instante más exigente para la estructura."
    )
    ax.text(
        0.97, 0.06, texto,
        transform=ax.transAxes,
        fontsize=8.5,
        verticalalignment="bottom",
        horizontalalignment="right",
        bbox=dict(boxstyle="round", facecolor="white", edgecolor="steelblue", alpha=0.92),
    )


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

    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Velocidad [m/s]")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")
    texto = (
        f"• Velocidad objetivo: {v_objetivo:.0f} m/s\n"
        f"• Instante crítico: t = {t_crit:.2f} s\n"
        f"• Interpretación: representa el momento del vuelo en que\n"
        f"la sonda alcanza la velocidad establecida."
    )
    ax.text(
        0.97, 0.06, texto,
        transform=ax.transAxes,
        fontsize=8.5,
        verticalalignment="bottom",
        horizontalalignment="right",
        bbox=dict(boxstyle="round", facecolor="white", edgecolor="steelblue", alpha=0.92),
    )

  OPCIONES = [
      ("1. Balance de masas \n de propelente", "1. Balance de masas de propelente", graficar_1),
      ("2. Calibracion del sensor \n de presion dinamica", "2. Calibración del sensor de presión dinámica", graficar_2),
      ("3. Reconstruccion de \n la trayectoria", "3. Reconstrucción de la trayectoria", graficar_3),
      ("4. Estimacion de la \n densidad atmosferica", "4. Estimación de densidad atmosférica", graficar_4),
      ("5. Calculo de  \n aceleracion estructural", "5. Aceleración estructural", graficar_5),
      ("6. Instante critico \n del vuelo", "6. Instante crítico del vuelo", graficar_6),
  ]
  ETIQUETAS = [etiqueta for etiqueta, _, _ in OPCIONES]

  fig = plt.figure(figsize=(14, 8))

  ax_grafica = fig.add_axes([0.30, 0.20, 0.65, 0.70])
  ax_radio = fig.add_axes([0.03, 0.40, 0.18, 0.40])
  ax_slider = fig.add_axes([0.38, 0.07, 0.50, 0.04])

  radio = RadioButtons(ax_radio, ETIQUETAS)

  slider = Slider(
      ax_slider, "v_objetivo [m/s]", 300, 1000, valinit=340, valstep=1
  )

  def actualizar(_=None):
    # Limpia el eje y llama a la funcion del boton elegido

    indice = ETIQUETAS.index(radio.value_selected)

    ax_grafica.clear()
    ax_grafica.set_title(OPCIONES[indice][1])

    if indice == 5:  # caso epsecial para el slider
      ax_slider.set_visible(True)
      graficar_6(ax_grafica, slider.val)

    else:
      ax_slider.set_visible(False)
      OPCIONES[indice][2](ax_grafica)

    fig.canvas.draw_idle()

  radio.on_clicked(actualizar)
  slider.on_changed(actualizar)
  actualizar()  # Para arreglar lo de que no sale a la primera
  plt.show()
