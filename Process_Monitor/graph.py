import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Create a figure and axis
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# Draw UserDetails entity
user_box = patches.FancyBboxPatch((1, 6), 3, 3, boxstyle="round,pad=0.1", edgecolor="black", facecolor="lightblue")
ax.add_patch(user_box)
ax.text(2.5, 8.7, "UserDetails", ha='center', fontsize=12, fontweight='bold')
ax.text(1.2, 8.2, "id (PK)", fontsize=10)
ax.text(1.2, 7.6, "user_name", fontsize=10)

# Draw ProcessesDetails entity
proc_box = patches.FancyBboxPatch((6, 4), 3.5, 5, boxstyle="round,pad=0.1", edgecolor="black", facecolor="lightgreen")
ax.add_patch(proc_box)
ax.text(7.75, 8.7, "ProcessesDetails", ha='center', fontsize=12, fontweight='bold')
ax.text(6.2, 8.2, "PID (PK)", fontsize=10)
ax.text(6.2, 7.6, "Name", fontsize=10)
ax.text(6.2, 7.0, "Memory_Usage", fontsize=10)
ax.text(6.2, 6.4, "CPU_Usage", fontsize=10)
ax.text(6.2, 5.8, "usr_name (FK)", fontsize=10)

# Draw relationship line and labels
ax.annotate("", xy=(6, 6.2), xytext=(4, 7.5),
            arrowprops=dict(arrowstyle="->", lw=2))
ax.text(4.5, 7.7, "1", fontsize=10, fontweight='bold')
ax.text(5.5, 6.3, "∞", fontsize=14, fontweight='bold')

# Save the diagram to a file
plt.tight_layout()
plt.savefig("ER_Diagram_Django_Models.png", dpi=300)
plt.show()
