import math
import streamlit as st

# ===== Fungsi hitung jarak haversine =====
def haversine_nm(lat1, lon1, lat2, lon2):
    """
    Menghitung jarak antar 2 koordinat (lat, lon) dalam Nautical Miles (NM).
    Input dalam derajat desimal.
    """
    # Konversi derajat ke radian
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Radius bumi dalam Nautical Miles
    R = 3440.065  

    # Selisih koordinat
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    # Rumus haversine
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    d = R * c

    return d

# ===== Streamlit UI =====
st.title("🌊 Kalkulator Rute Kapal dengan Waypoint")

st.markdown("""
Aplikasi ini menghitung **jarak laut & ETA** berdasarkan koordinat asal, waypoint, dan tujuan.
""")

# Input kecepatan kapal
speed = st.number_input("Kecepatan kapal (knots)", min_value=1.0, value=10.0, step=0.5)

# Input asal
st.subheader("🟢 Titik Asal")
lat1 = st.number_input("Latitude Asal", value=-6.121435, format="%.6f")
lon1 = st.number_input("Longitude Asal", value=106.774124, format="%.6f")

# Input waypoint
st.subheader("📍 Waypoints (opsional)")
num_wp = st.number_input("Jumlah Waypoint", min_value=0, max_value=10, value=0, step=1)

waypoints = []
for i in range(num_wp):
    st.markdown(f"**Waypoint {i+1}**")
    wplat = st.number_input(f"Latitude WP{i+1}", value=0.0, format="%.6f", key=f"wplat{i}")
    wplon = st.number_input(f"Longitude WP{i+1}", value=0.0, format="%.6f", key=f"wplon{i}")
    waypoints.append((wplat, wplon))

# Input tujuan
st.subheader("🔴 Titik Tujuan")
lat2 = st.number_input("Latitude Tujuan", value=-7.250445, format="%.6f")
lon2 = st.number_input("Longitude Tujuan", value=112.768845, format="%.6f")

# ===== Hitung total jarak =====
if st.button("Hitung Rute"):
    points = [(lat1, lon1)] + waypoints + [(lat2, lon2)]
    
    total_jarak = 0
    detail = []
    for i in range(len(points)-1):
        d = haversine_nm(points[i][0], points[i][1], points[i+1][0], points[i+1][1])
        total_jarak += d
        detail.append((i+1, d))
    
    waktu_jam = total_jarak / speed
    jam = int(waktu_jam)
    menit = int((waktu_jam - jam) * 60)

    st.success(f"**Total Jarak: {total_jarak:.2f} NM**")
    st.success(f"**Estimasi Waktu: {jam} jam {menit} menit (dengan kecepatan {speed} knots)**")

    st.subheader("📊 Detail Segmen:")
    for seg, d in detail:
        st.write(f"Segmen {seg}: {d:.2f} NM")
