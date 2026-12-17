"""Draw the physical examples in Russian and English.

Set DAGSELECT_CHAMBERS_DIR to the extracted lt_interventions_standard_v1
directory. Run python scripts/make_q1_physics.py from the repository root.
"""

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.patheffects as effects  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dagselect import physics, plots  # noqa: E402
from dagselect.experiment_chambers import data_directory  # noqa: E402

OUTPUT = physics.RESULTS / "physics"
# Coordinates and type sizes in points.
WIDTH, HEIGHT = 540, 260
INK = "#263747"
BLUE, ORANGE = "#176cc0", "#ce570e"
CHANNELS = ("#bf3033", "#00824f", BLUE, INK, ORANGE, "#007b86")


def _figure():
    return plt.figure(figsize=(WIDTH / 72, HEIGHT / 72), dpi=144)


def _axes(fig, x, y, w, h):
    return fig.add_axes([x / WIDTH, y / HEIGHT, w / WIDTH, h / HEIGHT])


def _drawing(fig, x, y, w, h):
    ax = _axes(fig, x, y, w, h)
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.set_axis_off()
    return ax


def _heading(fig, x, text):
    return fig.text(
        x / WIDTH,
        245 / HEIGHT,
        text,
        fontsize=11,
        va="center",
        ha="center",
    )


def _label(ax, x, y, text, color=INK):
    ax.text(x, y, text, color=color, ha="center", va="center", fontsize=10)


def _arrow(ax, x, end, y, color=INK):
    ax.annotate(
        "",
        (end, y),
        (x, y),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.5, shrinkB=0),
    )


def _space(ax, wave, en):
    ax.set_xlim(0, wave.length)
    ax.set_xticks(
        np.linspace(0, wave.length, 5),
        ["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"],
    )
    ax.set_xlabel("Position $x$" if en else "Координата $x$")


def _field(fig, wave, en):
    title = "Damped wave" if en else "Затухающая волна"
    _heading(fig, 135, title + "  $u(x,t)$")
    ax = _axes(fig, 45, 39, 166, 184)
    # Centre cells on the simulation grid and close the periodic boundary.
    ax.grid(False)
    mesh = ax.pcolormesh(
        np.r_[wave.x, wave.length],
        wave.t,
        np.c_[wave.u, wave.u[:, 0]],
        shading="nearest",
        cmap="RdBu_r",
        vmin=-1,
        vmax=1,
    )
    _space(ax, wave, en)
    ax.set_ylim(wave.t[0], wave.t[-1])
    ax.set_yticks(np.linspace(0, 2, 5))
    ax.set_ylabel("Model time $t$" if en else "Модельное время $t$")
    fig.colorbar(
        mesh, cax=_axes(fig, 221, 39, 8, 184), ticks=np.linspace(-1, 1, 5)
    )
    return ax


def _spring(ax, a, b):
    x = np.linspace(a + 8, b - 8, 10)
    y = 55 + np.array([0] + [5, -5] * 4 + [0])
    ax.plot(np.r_[a, x, b], np.r_[55, y, 55], color=INK, lw=1.35)


def _damper(ax, a, b):
    mid = (a + b) / 2
    ax.plot([a, mid - 10], [30, 30], color=INK, lw=1.4)
    ax.plot(
        [mid + 10, mid - 10, mid - 10, mid + 10],
        [36, 36, 24, 24],
        color=INK,
        lw=1.4,
    )
    ax.plot([mid, mid], [26, 34], color=INK, lw=2)
    ax.plot([mid, b], [30, 30], color=INK, lw=1.4)


def _mechanism(ax):
    for x, sign in ((6, -1), (230, 1)):
        ax.plot([x, x], [10, 76], color=INK, lw=2)
        for y in range(10, 76, 6):
            ax.plot([x, x + sign * 5], [y, y + 5], color=INK, lw=0.8)
    for x, name, color in ((55, "$m_1$", BLUE), (145, "$m_2$", ORANGE)):
        ax.add_patch(
            Rectangle((x, 16), 36, 53, ec=color, fc=color + "18", lw=1.5)
        )
        _label(ax, x + 18, 42, name, color)
    _arrow(ax, 13, 55, 55)
    _label(ax, 33, 68, "$f$")
    for a, b, name in ((91, 145, "$s_{12}$"), (181, 230, "$s_2$")):
        _spring(ax, a, b)
        _label(ax, (a + b) / 2, 70, name)
    for a, b, name in ((6, 55, "$d_1$"), (91, 145, "$d_{12}$")):
        _damper(ax, a, b)
        _label(ax, (a + b) / 2, 14, name)


def mechanisms(wave, motion, en):
    fig = _figure()
    _field(fig, wave, en)
    _heading(fig, 410, "Two coupled masses" if en else "Две связанные массы")
    _mechanism(_drawing(fig, 292, 143, 236, 83))
    ax = _axes(fig, 307, 39, 219, 89)
    t, q, spacing = motion
    keep = t <= 50
    for i, (color, marker) in enumerate(((BLUE, "o"), (ORANGE, "s"))):
        ax.plot(
            t[keep],
            q[keep, i],
            label=rf"$q_{i + 1}$",
            color=color,
            lw=1.45,
            marker=marker,
            markevery=spacing,
            ms=4.7,
            mec="white",
            mew=0.6,
        )
    ax.set(
        xlim=(-0.6, 50),
        ylim=(-4.8, 2.2),
        yticks=[-4, -2, 0, 2],
        ylabel="Displacement" if en else "Смещение",
        xlabel="Model time since first record"
        if en
        else "Модельное время от первой записи",
    )
    ax.legend(loc="lower right", ncol=2, fontsize=9, columnspacing=1.2)
    return fig


def wave_animation(wave, en):
    fig = _figure()
    field = _field(fig, wave, en)
    marker = field.axhline(
        0,
        color=INK,
        lw=1.3,
        clip_on=False,
        zorder=5,
        path_effects=[effects.withStroke(linewidth=2.7, foreground="white")],
    )
    title = _heading(fig, 415, "")
    ax = _axes(fig, 309, 39, 217, 184)
    _space(ax, wave, en)
    ax.set_ylim(-1.05, 1.05)
    ax.set_ylabel("Displacement $u$" if en else "Смещение $u$")
    ax.axhline(0, color=plots.AXIS, lw=1)
    (line,) = ax.plot(
        np.r_[wave.x, wave.length], np.zeros(len(wave.x) + 1), color=BLUE
    )

    def update(i):
        title.set_text(
            ("Profile at" if en else "Профиль при") + f" $t={wave.t[i]:.3f}$"
        )
        marker.set_ydata([wave.t[i]] * 2)
        line.set_ydata(np.r_[wave.u[i], wave.u[i, 0]])

    return fig, update


def _optics(ax, en):
    # The infrared sensors face the beam at successive positions along it.
    ax.add_patch(Rectangle((15, 57), 212, 82, fc="#f4f6f7", ec=INK, lw=1))
    ax.add_patch(
        Polygon(
            [(36, 71), (226, 59), (226, 137), (36, 125)],
            fc="#ffe6aa",
            ec="none",
        )
    )
    for y in (57, 139):
        ax.plot([15, 227], [y, y], color=INK, lw=2.2)
    for x, end in ((44, 85), (113, 165), (193, 220)):
        _arrow(ax, x, end, 98, "#995300")
    _label(ax, 139, 112, "Light" if en else "Свет", "#854600")

    # Supply terminals, ammeter and RGB package.
    for x, y, sign in ((20, 163, "+"), (31, 147, "−")):
        ax.plot([x, x, 64], [128, y, y], color=INK, lw=1.2)
        ax.add_patch(Circle((64, y), 1.8, ec=INK, fc="white", zorder=3))
        _label(ax, 73, y, sign)
    ax.add_patch(Circle((42, 163), 10, ec=INK, fc="white", lw=1.4, zorder=3))
    _label(ax, 42, 163, "A")
    _label(ax, 42, 185, "Current" if en else "Ток")
    ax.add_patch(
        Rectangle((14, 68), 23, 60, fc="white", ec=INK, lw=1.3, zorder=3)
    )
    for label, y, color in zip("RGB", (115, 98, 81), CHANNELS):
        ax.add_patch(Circle((26, y), 5.4, fc=color, zorder=4))
        _label(ax, 5, y, label, color)
    _label(ax, 26, 36, "LED" if en else "RGB")

    _label(ax, 139, 185, "Polarisers" if en else "Поляризаторы")
    for x, number in ((99, "1"), (179, "2")):
        ax.add_patch(
            Ellipse(
                (x, 98),
                19,
                78,
                fc="#e3edf3",
                ec="#526978",
                lw=1.2,
                hatch="///",
            )
        )
        _label(ax, x, 156, number)
    _label(ax, 139, 11, "Infrared sensors" if en else "ИК-датчики")
    for i, (x, color) in enumerate(
        zip((60, 139, 211), (*CHANNELS[-2:], plots.SECONDARY)), 1
    ):
        ax.add_patch(Rectangle((x - 8, 58), 16, 10, fc=INK))
        ax.add_patch(Rectangle((x - 6, 68), 12, 5, fc=color))
        _label(ax, x, 36, str(i), color)


def tunnel(t, values, en, animated=False):
    fig = _figure()
    _heading(fig, 130, "Light tunnel" if en else "Световой туннель")
    _optics(_drawing(fig, 7, 31, 230, 195), en)
    title = _heading(
        fig,
        396,
        "Settings and raw counts" if en else "Настройки и отсчёты датчиков",
    )
    names = ("R", "G", "B") + (
        ("Current", "IR 1", "IR 2") if en else ("Ток", "ИК 1", "ИК 2")
    )
    scales = [(0, 85)] * 3 + [(65, 95), (5000, 20000), (0, 4000)]
    selectors = []
    for i, (name, scale, color, marker) in enumerate(
        zip(names, scales, CHANNELS, "o^sDos")
    ):
        y = 40 + (5 - i) * 31
        ax = _axes(fig, 312, y, 188 if animated else 215, 29)
        fig.text(
            264 / WIDTH,
            (y + 14.5) / HEIGHT,
            name,
            color=color,
            ha="center",
            va="center",
        )
        low, high = scale
        pad = (high - low) * 0.25
        ax.grid(False)
        ax.set(xlim=(-0.2, 7.8), ylim=(low - pad, high + pad), yticks=scale)
        ax.tick_params(length=0)
        ax.vlines(t, low - pad, high + pad, color=plots.GRID, lw=0.75)
        ax.plot(
            t,
            values[:, i],
            ls="none",
            marker=marker,
            ms=4.2,
            mew=0,
            color=color,
            alpha=0.45 if animated else 1,
        )
        if i < 5:
            ax.tick_params(labelbottom=False)
            ax.spines["bottom"].set_visible(False)
        else:
            ax.set_xlabel(
                "Time since first record (s)"
                if en
                else "Время от первой записи, с"
            )
        if animated:
            bar = ax.axvline(0, color="#ffdd86", lw=5, zorder=1)
            (dot,) = ax.plot(
                [],
                [],
                marker=marker,
                ms=6.5,
                color=color,
                mec="white",
                mew=0.7,
            )
            count = fig.text(
                535 / WIDTH,
                (y + 14.5) / HEIGHT,
                "",
                color=color,
                ha="right",
                va="center",
            )
            selectors.append((bar, dot, count))

    def update(i):
        caption = "Record" if en else "Запись"
        unit = "s" if en else "с"
        title.set_text(f"{caption} {i + 1}/{len(t)}     $t={t[i]:.3f}$ {unit}")
        for (bar, dot, count), value in zip(selectors, values[i]):
            bar.set_xdata([t[i]] * 2)
            dot.set_data([t[i]], [value])
            count.set_text(f"{value:g}")

    return fig, update


def _gif(path, drawing, indices, delays):
    fig, update = drawing
    frames = []
    for i in indices:
        update(i)
        fig.canvas.draw()
        image = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert(
            "RGB"
        )
        # A fixed palette keeps the static part of the figure steady.
        frames.append(
            image.quantize(
                palette=frames[0] if frames else None, dither=Image.Dither.NONE
            )
        )
    plt.close(fig)
    frames[0].save(
        path, save_all=True, append_images=frames[1:], loop=0, duration=delays
    )


def main():
    plots.configure()
    wave = physics.damped_wave()
    motion = physics.motion()
    time, values, medians = physics.tunnel_signals(data_directory())
    for en, folder in ((False, OUTPUT), (True, OUTPUT / "en")):
        folder.mkdir(parents=True, exist_ok=True)
        for name, fig in (
            ("mechanisms", mechanisms(wave, motion, en)),
            ("tunnel", tunnel(time, values, en)[0]),
        ):
            fig.savefig(folder / f"{name}.png", dpi=360)
            plt.close(fig)
        _gif(
            folder / "wave.gif",
            wave_animation(wave, en),
            range(0, len(wave.t), 4),
            100,
        )
        # Double the elapsed time between successive settings, then pause.
        delays = (np.diff(time) * 200).round().astype(int) * 10
        _gif(
            folder / "tunnel.gif",
            tunnel(time, values, en, animated=True),
            range(len(time)),
            [*delays, 1200],
        )
    with (OUTPUT / "tunnel_medians.csv").open(
        "w", encoding="utf-8", newline=""
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=medians[0].keys())
        writer.writeheader()
        writer.writerows(medians)


if __name__ == "__main__":
    main()
