import numpy as np

from matematicas.Interpolación1D import my_interp_linear, np_interp
from physics.datos import (
    altitudes_tab,
    densidades_tab,
    t_vuelo,
)
from physics.trayectoria import v_vuelo


def calcular_densidad_atmosferica(h):
    """Apartado 4: Densidad ρ(t) interpolando la tabla en la altitud h(t)."""
    t = t_vuelo
    v = v_vuelo(t) if callable(v_vuelo) else v_vuelo

    rho = my_interp_linear(h, altitudes_tab, densidades_tab)
    e_np = np.max(np.abs(rho - np_interp(h, altitudes_tab, densidades_tab)))

    fuera = h > altitudes_tab[-1]
    t_sal = t[fuera][0] if fuera.any() else None

    q = np.where(fuera, np.nan, 0.5 * rho * v ** 2)
    iq = np.nanargmax(q)

    return {
        "t": t,
        "h": h,
        "rho": rho,
        "e_np": e_np,
        "t_sal": t_sal,
        "t_q": t[iq],
        "idx_q": iq,
        "q_max": q[iq],
        "h_q": h[iq],
    }


def apartado_4(h):
    """Compatibilidad con el nombre utilizado anteriormente."""
    return calcular_densidad_atmosferica(h)
