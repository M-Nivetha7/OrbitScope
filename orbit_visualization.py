from skyfield.api import load, EarthSatellite
import numpy as np
import plotly.graph_objects as go

ts = load.timescale()

# Example TLE (ISS)
l1 = "1 25544U 98067A   24001.00000000  .00016717  00000+0  10270-3 0  9000"
l2 = "2 25544  51.6434  32.8614 0007417  94.1252  37.9215 15.50000000 00000"

sat = EarthSatellite(l1, l2, "Satellite", ts)

t = ts.utc(2024, 1, 1, range(0, 90))

g = sat.at(t)
x, y, z = g.position.km

fig = go.Figure()

fig.add_trace(go.Scatter3d(
    x=x,
    y=y,
    z=z,
    mode='lines',
    name='Orbit Path'
))

# Earth sphere
r = 6371
phi = np.linspace(0, np.pi, 50)
theta = np.linspace(0, 2*np.pi, 50)

phi, theta = np.meshgrid(phi, theta)

xe = r*np.sin(phi)*np.cos(theta)
ye = r*np.sin(phi)*np.sin(theta)
ze = r*np.cos(phi)

fig.add_trace(go.Surface(
    x=xe,
    y=ye,
    z=ze,
    opacity=0.6
))

fig.update_layout(
    title="3D Satellite Orbit Visualization",
    scene=dict(
        xaxis_title="X (km)",
        yaxis_title="Y (km)",
        zaxis_title="Z (km)"
    )
)

fig.show()