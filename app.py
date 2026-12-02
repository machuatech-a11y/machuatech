from flask import Flask, render_template

app = Flask(__name__, static_folder="public", static_url_path="")

PROBLEMS = [
    ("🌫️", "Night & Fog Blindness", "Small wooden fishing boats frequently operate in darkness, rough weather, or dense fog without commercial tracking transponders."),
    ("🚢", "Invisible to Large Ships", "Massive cargo ships rely on radar where small wooden boats blend into ocean wave noise and are often spotted too late (under 1 nautical mile)."),
    ("💥", "High Risk of Collisions", "Without early warning of an approaching vessel's speed and path, small boats have seconds to react."),
    ("🌊", "Sudden Capsizing in Rough Swells", "Heavy waves and sudden tilts can overturn small vessels without alerting anyone on shore."),
    ("🆘", "Delayed Rescue Response", "Without an automated distress beacon carrying exact GPS coordinates, rescue teams lose critical time searching open water."),
]

PROTECTIONS = [
    ("Smart Collision Avoidance", "Continuously listens for broadcasts from nearby commercial ships and compares their path against the fishing boat's GPS position. Warns the fisherman early via a clear display, Green/Yellow/Red lights, and escalating audio alarms."),
    ("Intelligent Capsize Detection", "Built-in motion sensors constantly track the boat's tilt and balance. It ignores normal wave rocking, warns against dangerous angles, and automatically detects a severe capsize, reinforced by water-contact sensing."),
    ("One-Touch & Automatic SOS Beacon", "Features a large, easy-to-press physical SOS button alongside automatic capsize activation. Instantly transmits the boat's exact GPS coordinates to shore stations via cellular networks with clear visual and audio confirmation."),
]

GALLERY = [
    ("3D CAD Assembly", "Dassault Systèmes"),
    ("Electronics & Sensor Integration", "Prototype boards"),
    ("Field Testing Mockups", "On-water trials"),
]

FOUNDERS = [
    ("Arush Dash", "CEO, Design Head, Coding Head"),
    ("Sagnik Sengupta", "Marketing Head, Research Head"),
    ("Shayan Dutta", "Design Head, Manufacturing Head, Prototyping Head"),
    ("Arkodeep Kundu", "Programming Head, Electronics Head, Inventory Manager"),
    ("Anik Ganguly", "AI Head, Critical Evaluator, Research Head"),
    ("Arav Sharan", "Marketing Head, Research Head, Media Manager"),
]


@app.template_filter("slug")
def slug(name):
    return name.lower().replace(" ", "-")


@app.template_filter("initials")
def initials(name):
    return "".join(p[0] for p in name.split()[:2])


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/problem")
def problem():
    return render_template("problem.html", problems=PROBLEMS)


@app.route("/neerpehra")
def neerpehra():
    return render_template("neerpehra.html", protections=PROTECTIONS, gallery=GALLERY)


@app.route("/founders")
def founders():
    return render_template("founders.html", founders=FOUNDERS)


if __name__ == "__main__":
    app.run(debug=True)
