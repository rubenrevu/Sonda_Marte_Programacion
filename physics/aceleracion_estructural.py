def main():
    # --- Cálculos ---
    a = calcular_aceleracion(t_vuelo, v_vuelo)
    a_exacta = aceleracion_analitica(t_vuelo)
    error = calcular_error(a, a_exacta)
    i_max, t_max, a_max = buscar_maximo(t_vuelo, a)

    # --- Resultados e interpretación física ---
    print(f"Aceleración máxima: {a_max:.2f} m/s^2 ({a_max / G0:.2f} g) "
          f"en t = {t_max:.0f} s.")
    print("Es el instante de máxima pendiente de la curva de velocidad; "
          "las cargas estructurales sobre la carga de pago son máximas ahí.")
    print(f"Aceleración inicial: {a[0]:.3f} m/s^2 y final: {a[-1]:.3f} m/s^2 "
          "(el cohete casi no acelera al principio ni al final de la curva).")
    print(f"Error máximo respecto a la derivada exacta: {error.max():.4f} m/s^2 "
          f"(interior: {error[1:-1].max():.4f}, extremos: "
          f"{max(error[0], error[-1]):.4f}).")
    print("El error es mayor en los extremos porque allí se usa un esquema de "
          "orden 1 en lugar del central de orden 2.")

    # --- Gráficas ---
    dibujar_aceleracion(t_vuelo, a, a_exacta, error, i_max, G0)


if __name__ == "__main__":
    main()
