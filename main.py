from flask import Flask, render_template, request
from PIL import Image
import os
import numpy as np

app = Flask(__name__)

def rgb_to_hex(rgb):
    return '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/uploads", methods=["POST"])
def uploads():
    file = request.files["image"]

    path = os.path.join("static", "uploads", file.filename)
    file.save(path)

    image = Image.open(path).convert("RGB")
    image_array = np.array(image)

    pixels = image_array.reshape(-1, 3)

    colors, counts = np.unique(pixels, axis=0, return_counts=True)
    sorted_indices = np.argsort(counts)[::-1]

    top_colors = colors[sorted_indices][:10]

    color_data = []

    for i in range(len(top_colors)):
        hex_color = rgb_to_hex(top_colors[i])
        color_data.append(hex_color)

    return render_template("result.html", colors=color_data)

if __name__ == "__main__":
    app.run(debug=True)