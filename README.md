# OrbitScope

OrbitScope is a simple Python project that visualizes the orbit of a satellite in 3D around Earth using real orbital parameters.

It uses **Skyfield** to compute satellite positions from TLE data and **Plotly** to render an interactive 3D visualization.

---

## Features

* 3D visualization of satellite orbit
* Earth rendered as a sphere
* Interactive rotation and zoom
* Orbit calculated using real orbital mechanics

---

## Technologies Used

* Python
* Skyfield
* Plotly
* NumPy
* Pandas

---

## Project Setup

### 1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/OrbitScope.git
cd OrbitScope
```

### 2. Create a virtual environment

```
python3 -m venv venv
```

### 3. Activate the virtual environment

Mac / Linux:

```
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

### 4. Install dependencies

```
pip install skyfield plotly numpy pandas
```

---

## Run the Project

```
python3 orbit_visualization.py
```

This will open an interactive 3D visualization of a satellite orbit around Earth.

---

<img width="1468" height="795" alt="Screenshot 2026-03-09 at 6 31 59 PM" src="https://github.com/user-attachments/assets/b4628ce1-94df-4fc4-8e8b-734f25df0f18" />



## Project Structure

```
OrbitScope
│
├── orbit_visualization.py
├── README.md
└── requirements.txt
```

---

## Requirements

```
skyfield
plotly
numpy
pandas
```

---

## Future Improvements

* Visualize multiple satellites
* Add space debris tracking
* Real-time orbit updates
* Satellite trajectory prediction
* Web dashboard visualization

---

## Author

M. Nivetha




