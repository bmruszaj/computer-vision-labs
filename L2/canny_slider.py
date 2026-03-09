import cv2
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

img = cv2.imread("Monety_szare_szum.bmp", cv2.IMREAD_GRAYSCALE)
if img is None:
    raise FileNotFoundError("Nie znaleziono pliku 'Monety_szare_szum.bmp' w bieżącym katalogu.")

fig, axes = plt.subplots(1, 4, figsize=(15, 5))

plt.subplots_adjust(bottom=0.30, wspace=0.2)

low_init, high_init = 50, 150
sigma_init = 1.0

denoisers = [
    ("Gaussian 5x5", lambda s: lambda x: cv2.GaussianBlur(x, (5,5), s)),
    ("Median 5x5",   lambda s: lambda x: cv2.medianBlur(x, 5)),
    ("Gaussian 3x3", lambda s: lambda x: cv2.GaussianBlur(x, (3,3), s)),
    ("Median 3x3",   lambda s: lambda x: cv2.medianBlur(x, 3)),
]

edges_images = []
for i, (name, fn_factory) in enumerate(denoisers):
    fn = fn_factory(sigma_init)
    img_d = fn(img)
    edges = cv2.Canny(img_d, threshold1=low_init, threshold2=high_init, L2gradient=True)
    edges_images.append(edges)
    axes[i].imshow(edges, cmap='hot', vmin=0, vmax=255)
    sigma_text = f", σ={sigma_init:.1f}" if "Gaussian" in name else ""
    axes[i].set_title(f"{name}{sigma_text}\nlow={low_init}, high={high_init}")
    axes[i].axis('off')


axcolor = 'lightgoldenrodyellow'
ax_low   = plt.axes([0.20, 0.15, 0.65, 0.03], facecolor=axcolor)
ax_high  = plt.axes([0.20, 0.10, 0.65, 0.03], facecolor=axcolor)
ax_sigma = plt.axes([0.20, 0.05, 0.65, 0.03], facecolor=axcolor)

s_low   = Slider(ax_low,   'Dolny próg',  0, 255, valinit=low_init,   valstep=1)
s_high  = Slider(ax_high,  'Górny próg',  0, 255, valinit=high_init,  valstep=1)
s_sigma = Slider(ax_sigma, 'Sigma (σ)',   0.1, 5.0, valinit=sigma_init, valstep=0.1)


def update(val):
    low = int(s_low.val)
    high = int(s_high.val)
    sigma = s_sigma.val

    if low >= high:
        low = max(0, high - 1)
        s_low.set_val(low)

    for i, (name, fn_factory) in enumerate(denoisers):
        fn = fn_factory(sigma)
        img_d = fn(img)
        new_edges = cv2.Canny(img_d, threshold1=low, threshold2=high, L2gradient=True)
        axes[i].images[0].set_data(new_edges)
        sigma_text = f", σ={sigma:.1f}" if "Gaussian" in name else ""
        axes[i].set_title(f"{name}{sigma_text}\nlow={low}, high={high}")

    fig.canvas.draw_idle()

s_low.on_changed(update)
s_high.on_changed(update)
s_sigma.on_changed(update)

plt.suptitle("Porównanie filtracji i progów Canny'ego", y=0.95)
plt.show()
