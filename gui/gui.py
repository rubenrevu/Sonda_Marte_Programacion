import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import RadioButtons, Slider
from physics.instante_critico import resolver_instante_critico, funcion_velocidad
# from physics.aceleracion_estructural import 
from physics.sensor_presion import calibracion_sensor
# from physics.densidad_atmosferica import
from physics.balance_masas import resolver_balance_masas
# from physics.integracion_reconstruccion_trayectoria import
from physics.datos import P_sensor, V_sensor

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


#import physics.sistema_lineal_ecuaciones as fis_lineal
# datos_ap1 = fis_lineal.resolver_balance_masas()


# def graficar_1(ax, datos):
#   ax.clear()
#   masas_t = datos["masas_kg"] / 1000.0
#   etiquetas = ["m1", "m2", "m3"]
#   colores = ["#4C72B0", "#55A868", "#C44E52"]

#   barras = ax.bar(etiquetas, masas_t, color=colores, width=0.8)
#   for barra, val in zip(barras, masas_t):
#     ax.text(
#         barra.get_x() + barra.get_width() / 2.0,
#         val + 0.25,
#         f"{val:.2f} t",
#         ha="center",
#         va="bottom",
#         fontsize=10,
#     )

#   ax.set_title("1. Balance de masas de propergol", fontsize=13, pad=10)
#   ax.set_ylabel("Masa de propergol [t]", fontsize=10.5)
#   ax.set_ylim(0, max(masas_t) * 1.06)
#   ax.set_yticks([0, 5, 10, 15, 20])

#   ax.text(
#       0.0,
#       -0.13,
#       datos["texto_info"],
#       transform=ax.transAxes,
#       fontsize=9.2,
#       va="top",
#       ha="left",
#       linespacing=1.35,
#       wrap=True,
#       bbox=dict(
#           boxstyle="round,pad=0.5",
#           facecolor="#F0F0F0",
#           edgecolor="#888888",
#           linewidth=1.0,
#       ),
#   )
# # --- Configuración de la ventana (sin menú lateral) ---
# fig, ax = plt.subplots(figsize=(10, 8))
# plt.subplots_adjust(left=0.08, right=0.96, top=0.92, bottom=0.33)

# graficar_apartado_1(ax, datos_ap1)
# plt.show()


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



def graficar_3(ax):
    pass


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



fig = plt.figure(figsize=(12, 7))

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
