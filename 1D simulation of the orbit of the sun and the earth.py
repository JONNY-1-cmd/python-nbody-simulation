import numpy as np 

G= 6.67430e-11  # gravitational constant in m^3 kg^-1 s^-2
MASS_SUN = 1.989e30  # mass of the sun in kg
MASS_EARTH = 5.972e24  # mass of the earth in kg

def derivatives(t, state):
    x1,y1,vx1,vy1,x2,y2,vx2,vy2 = state
    dx = x2 - x1
    dy = y2 - y1
    r = np.sqrt(dx**2 + dy**2)
    force_magnitude = G * MASS_SUN * MASS_EARTH / r**2
    force_x = force_magnitude * (dx / r)
    force_y = force_magnitude * (dy / r)
    ax1 = force_x / MASS_SUN
    ay1 = force_y / MASS_SUN
    ax2 = -force_x / MASS_EARTH
    ay2 = -force_y / MASS_EARTH
    return np.array([vx1, vy1, ax1, ay1, vx2, vy2, ax2, ay2])

    return derivatives

import matplotlib.pyplot as plt
from scipy.inergrate import solve_ivp

AU = 1.496e11  # astronomical unit in meters
#Body 1: Sun
x1_0 = 0
y1_0 = 0
vx1_0 = 0
vy1_0 = 0

#Body 2: Earth
x2_0 = AU
y2_0 = 0
vx2_0 = 0
vy2_0 = 29780  # orbital velocity in m/

intial_state= [x1_0, y1_0, vx1_0, vy1_0, x2_0, y2_0, vx2_0, vy2_0]

one_year = 365.25 * 24 * 3600  # one year in seconds
t_span = [0, one_year]

t_eval = np.linspace(t_span[0], t_span[1], 1000)


print("Simulating Earth's orbit around the Sun...")
solution = solve_ivp(
    derivatives,
    t_span,
    y0 = inital_state,
    t_eval=t_eval,
    method='RK45'

)

print("simulation is complete.")    


sun_x = solution.y[0]
sun_y = solution.y[1]
earth_x = solution.y[4]
earth_y = solution.y[5] 

plt.figure(figsize=(8, 8))
plt.plot(sun_x,sun_y, label="sun", color="orange")
plt.plot(earth_x, earth_y, label="earth", colour="blue")


plt.title("Earth's Orbit around the Sun")
plt.xlabel("x position (m)")
plt.ylabel("y position (m)")
plt.axis('equal')
plt.legend()
plt.grid(True)
plt.axis("equal")
plt.show()