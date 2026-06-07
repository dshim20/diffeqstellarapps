import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

def get_star_data(temp_val, mass_factor):
    R_max = 8 * (mass_factor**0.5) * (1 + (temp_val/100)) 
    r = np.linspace(0, 25, 500)
    
    # hydrostatic equilibrium
    pressure = (mass_factor**2) * (1 - (r/R_max)**2)**2
    pressure[r > R_max] = 0
    
    # radiative transport
    temperature = temp_val * np.exp(- (r**2) / (0.4 * R_max**2))
    temperature[r > R_max] = 0
    
    return r, pressure, temperature, R_max

plt.style.use('dark_background')
fig = plt.figure(figsize=(14, 8))
ax_graph = fig.add_axes([0.08, 0.35, 0.35, 0.5])
ax_sim = fig.add_axes([0.55, 0.15, 0.4, 0.75])

init_t, init_m = 15.0, 1.0
r, p, t, r_max = get_star_data(init_t, init_m)

line_p, = ax_graph.plot(r, p, color='#ff4d4d', lw=3, label='Pressure (P)')
line_t, = ax_graph.plot(r, t, color='#4db8ff', lw=3, label='Temperature (T)')
ax_graph.set_ylim(0, 35) 
ax_graph.set_xlim(0, 25)
ax_graph.set_title("Stellar DE Solutions", fontsize=14)
ax_graph.legend()

res = 300
limit = 25
x = np.linspace(-limit, limit, res)
y = np.linspace(-limit, limit, res)
X, Y = np.meshgrid(x, y)
Dist = np.sqrt(X**2 + Y**2)

star_plot = ax_sim.imshow(np.interp(Dist, r, t), cmap='inferno', 
                          extent=[-limit, limit, -limit, limit], vmin=0, vmax=40)
ax_sim.axis('off')
star_text = ax_sim.text(-23, 22, '', color='white', fontsize=12, fontweight='bold')

ax_t = fig.add_axes([0.2, 0.15, 0.6, 0.03])
t_slider = Slider(ax_t, 'Core Temp', 5.0, 40.0, valinit=init_t, color='#4db8ff')
ax_m = fig.add_axes([0.2, 0.10, 0.6, 0.03])
m_slider = Slider(ax_m, 'Star Mass', 0.1, 4.0, valinit=init_m, color='#ff4d4d')

def update(val):
    new_r, new_p, new_t, new_rmax = get_star_data(t_slider.val, m_slider.val)
    line_p.set_ydata(new_p)
    line_t.set_ydata(new_t)
    
    new_img = np.interp(Dist, new_r, new_t)
    new_img[Dist > new_rmax] = 0
    star_plot.set_data(new_img)
    
    # Update Classification Label
    if t_slider.val < 10: label = "Type: Red Dwarf"
    elif t_slider.val < 20: label = "Type: Yellow Main Sequence (Sun-like)"
    else: label = "Type: Blue Giant"
    star_text.set_text(label)
    
    fig.canvas.draw_idle()

update(None)
t_slider.on_changed(update)
m_slider.on_changed(update)
plt.show()