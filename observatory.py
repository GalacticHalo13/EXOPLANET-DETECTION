import serial
import time
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.ticker as ticker
from matplotlib.widgets import Button
import csv

# --- CONFIG ---
PORT = 'COM7'
BAUD = 9600
MAX_POINTS = 300
CSV_FILE = "photometry_data.csv"

paused = False

# --- CONNECT ---
try:
    ser = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2)
    start_time = time.time()
    baseline_list = []
    print(f"🚀 Observatory Running on {PORT}")
except Exception as e:
    print(f"❌ Error: {e}")
    exit()


# --- CSV SETUP ---
csv_file = open(CSV_FILE, "w", newline='')
csv_writer = csv.writer(csv_file)

csv_writer.writerow([
    "Time_Sec",
    "Flux",
    "Normalized_Flux"
])

print("📁 Saving to photometry_data.csv")


# --- PLOT SETUP ---
plt.style.use('dark_background')

fig, ax = plt.subplots(figsize=(12,6))

x_data=[]
y_data=[]

line, = ax.plot([],[],
color='#00ffcc',
lw=2.5,
label='Live Flux')

ax.set_title("Real-Time Exoplanet Transit Detection",
fontsize=16,
color='#00ffcc')

ax.set_xlabel("Time (Seconds)")
ax.set_ylabel("Relative Brightness")


# GRID
ax.grid(True,alpha=0.3)

ax.xaxis.set_major_locator(ticker.MultipleLocator(5))

ax.set_ylim(0,2)

ax.axhline(y=1.0,
color='white',
linestyle='--',
alpha=0.4)



# --- PAUSE BUTTON ---
def toggle_pause(event):
    global paused
    paused = not paused

    if paused:
        print("⏸ Paused")
    else:
        print("▶ Running")


button_ax = fig.add_axes([0.8,0.02,0.1,0.05])

button = Button(button_ax,"Pause/Play")

button.on_clicked(toggle_pause)



# --- UPDATE FUNCTION ---
def update(frame):

    global paused

    if paused:
        return line,

    if ser.in_waiting>0:

        try:

            line_in=ser.readline().decode().strip()

            flux_raw=float(line_in)

            t=round(time.time()-start_time,2)


            # --- BASELINE ---
            if len(baseline_list)<30:

                baseline_list.append(flux_raw)

            baseline=sum(baseline_list)/len(baseline_list)

            norm_flux=flux_raw/baseline


            # --- STORE ---
            x_data.append(t)
            y_data.append(norm_flux)


            # --- CSV SAVE ---
            csv_writer.writerow([
                t,
                flux_raw,
                norm_flux
            ])


            # --- SCROLL WINDOW ---
            if len(x_data)>MAX_POINTS:

                x_data.pop(0)
                y_data.pop(0)


            line.set_data(x_data,y_data)


            ax.set_xlim(
            min(x_data),
            max(x_data)+1
            )


        except:

            pass


    return line,


ani=FuncAnimation(
fig,
update,
interval=50
)

plt.legend()

plt.show()


csv_file.close()

ser.close()

print("📡 Observatory stopped")