# mad_libs_generator_gui.py
import tkinter as tk
from tkinter import messagebox

def generate_story():
    """Generate and display the Mad Libs story using user input."""
    user_inputs = {key: entries[key].get() for key in placeholders}

    # Ensure all fields are filled
    if any(value.strip() == "" for value in user_inputs.values()):
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    story = template
    for key, value in user_inputs.items():
        story = story.replace(f"{{{key}}}", value)

    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, story)

# Template with placeholders
template = (
    "Today I went to the {place}. I saw a {adjective} {animal} {verb}ing on the {object}.\n"
    "Everyone around was so {emotion} that they started {verb2} too!"
)

placeholders = ["place", "adjective", "animal", "verb", "object", "emotion", "verb2"]

# Initialize main window
root = tk.Tk()
root.title("Mad Libs Generator")
root.geometry("500x600")
root.resizable(False, False)

# UI Header
tk.Label(root, text="Mad Libs Generator", font=("Arial", 20, "bold")).pack(pady=10)

entries = {}
for placeholder in placeholders:
    frame = tk.Frame(root)
    frame.pack(pady=5)
    tk.Label(frame, text=f"Enter a {placeholder}:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
    entry = tk.Entry(frame, width=30)
    entry.pack(side=tk.LEFT)
    entries[placeholder] = entry

# Generate Button
tk.Button(root, text="Generate Story", command=generate_story, font=("Arial", 14), bg="lightblue").pack(pady=20)

# Output Story Text Box
result_text = tk.Text(root, height=10, width=60, wrap=tk.WORD)
result_text.pack(pady=10)

# Start the GUI
root.mainloop()
