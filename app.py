from flask import Flask, render_template, request, redirect, url_for
import os

# Import your secret logic
from logic.degrees import load_data, shortest_path, dev_id_for_name, developers, projects

app = Flask(__name__)

# Load your custom dataset from your 'data' folder
# We do this once when the server starts
data_directory = os.path.join(os.path.dirname(__file__), "data")
load_data(data_directory)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Get names from the form (from the <select> names)
        name1 = request.form.get("name1")
        name2 = request.form.get("name2")

        # Convert names to IDs using your secret lookup
        source = dev_id_for_name(name1)
        target = dev_id_for_name(name2)

        # If names aren't found, re-render index but KEEP the dropdowns populated
        if source is None or target is None:
            return render_template("index.html", 
                                 developers=developers, 
                                 error="One or both developers not found.")

        # Call your secret BFS
        path = shortest_path(source, target)

        if path is None:
            return render_template("results.html", path=None, name1=name1, name2=name2)
        
        # Format the path for the timeline
        readable_path = []
        current_id = source
        for project_id, dev_id in path:
            readable_path.append({
                "dev1": developers[current_id]["name"],
                "project": projects[project_id]["title"],
                "dev2": developers[dev_id]["name"]
            })
            current_id = dev_id

        return render_template("results.html", path=readable_path, name1=name1, name2=name2)

    # For the initial GET request, pass developers to populate the dropdowns
    return render_template("index.html", developers=developers)

if __name__ == "__main__":
    app.run(debug=True)