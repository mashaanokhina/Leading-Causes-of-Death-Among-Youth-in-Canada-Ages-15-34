import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import pandas as pd

df = pd.read_csv('D:/Analytics/Python/Deathnumbers/clean_Deathnumbers.csv')

# Ensure numeric
df['Deaths'] = (
    df['Deaths']
    .astype(str)
    .str.replace(",", "", regex=False)
)
df['Deaths'] = pd.to_numeric(df['Deaths'], errors='coerce')

# Clean Year (string → int)
df['Year'] = df['Year'].astype(str).str.extract(r'(\d+)').astype(int)

# Group duplicates (IMPORTANT)
df = df.groupby(['Disease', 'Year'], as_index=False)['Deaths'].sum()
df['Disease'] = df['Disease'].astype(str).str.strip()
# Animation frames
frames = sorted(df["Year"].unique())
frames = [Year for Year in frames if Year != 23]

# Add final frame (2023) multiple times to hold it
final_frame = 2023
frames += [final_frame] * 15  # holds for 15 frames (~5 seconds at fps=3)
#color map
import matplotlib.cm as cm
import numpy as np

uni_diseases = df['Disease'].unique()
colors = plt.colormaps['tab20']
color_dict = {d: colors(i / len(uni_diseases)) for i, d in enumerate(uni_diseases)}

fig, ax = plt.subplots(figsize=(12, 6))

def animate(frame):
    ax.clear()
    plt.subplots_adjust(left=0.25)
    plt.subplots_adjust(top=0.85)
    plt.subplots_adjust(bottom=0.1)
    df_frame = df[df['Year'] == frame].copy()
    df_frame = df_frame.dropna(subset=['Deaths'])

    # Top 10 sorted correctly (ascending so highest is at top of barh)
    top10 = df_frame.nlargest(10, 'Deaths').sort_values('Deaths')
    ax.tick_params(axis='y', colors='#333', labelsize=12)
    abars = ax.barh(range(len(top10)), top10['Deaths'])
    for i, value in enumerate(top10['Deaths']):
        ax.text(value, i, f"{int(value):,}", va='center', ha='left', fontsize=11)

    ax.set_yticks(range(len(top10)))
    ax.set_yticklabels(top10['Disease'], fontsize=12)
    ax.set_title(f"Top 10 Causes of Death in {frame}", fontsize=18)
    ax.set_xlabel("Number of Deaths")
    ax.text(0.9, 0.1, str(frame),transform=ax.transAxes,ha='center',va='center',fontsize=22, color="#555",fontweight='bold')
    # Keep the scale stable
    ax.set_xlim(0, top10['Deaths'].max() * 1.1)
    #color
    color_dict = {d: colors(i / len(uni_diseases)) for i, d in enumerate(uni_diseases)}
    ax.barh(range(len(top10)), top10['Deaths'], color=[color_dict[d] for d in top10['Disease']])
    # Style
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#444')
    ax.spines['bottom'].set_color('#444')
    ax.tick_params(axis='x', colors='#555', labelsize=12)
    ax.tick_params(axis='y', colors='#555', labelsize=12)

anim = FuncAnimation(fig, animate, frames=frames, interval=400)

plt.tight_layout()
plt.show()

import matplotlib as mpl
mpl.rcParams['animation.ffmpeg_path'] = r"C:\Users\Masha\Downloads\ffmpeg\ffmpeg-2025-11-10-git-133a0bcb13-essentials_build\bin\ffmpeg.exe"

from matplotlib.animation import FFMpegWriter
writer = FFMpegWriter(fps=3, metadata=dict(artist='Me'), bitrate=1800)
anim.save('D:/Analytics/Python/Deathnumbers/death.mp4', writer=writer)
