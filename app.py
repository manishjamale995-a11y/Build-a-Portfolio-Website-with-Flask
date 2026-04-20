from flask import Flask, render_template_string

app = Flask(__name__)

# Sample data (edit this)
portfolio = {
    "name": "Manish Jamale",
    "title": "Python Developer | Flask Enthusiast",
    "about": "I build efficient backend systems and clean web apps using Python and Flask.",
    "skills": ["Python", "Flask", "MySQL", "JavaFX", "HTML", "CSS"],
    "projects": [
        {"name": "College Database System", "desc": "JavaFX + MySQL project to manage faculty and departments."},
        {"name": "News Web Scraper", "desc": "Python scraper to fetch real-time headlines."},
        {"name": "REST API with Flask", "desc": "Professional REST API with CRUD operations."}
    ],
    "email": "manish@example.com"
}

# HTML Template (inline)
template = """
<!DOCTYPE html>
<html>
<head>
    <title>{{ data.name }} | Portfolio</title>
    <style>
        body { font-family: Arial; margin: 0; background: #0f172a; color: #e2e8f0; }
        header { text-align: center; padding: 50px; background: #1e293b; }
        h1 { margin: 0; font-size: 40px; }
        section { padding: 30px; max-width: 900px; margin: auto; }
        .card { background: #1e293b; padding: 20px; margin: 15px 0; border-radius: 10px; }
        ul { list-style: none; padding: 0; }
        li { background: #334155; display: inline-block; margin: 5px; padding: 8px 12px; border-radius: 5px; }
        footer { text-align: center; padding: 20px; background: #1e293b; }
    </style>
</head>
<body>

<header>
    <h1>{{ data.name }}</h1>
    <p>{{ data.title }}</p>
</header>

<section>
    <h2>About Me</h2>
    <div class="card">{{ data.about }}</div>

    <h2>Skills</h2>
    <div class="card">
        <ul>
            {% for skill in data.skills %}
                <li>{{ skill }}</li>
            {% endfor %}
        </ul>
    </div>

    <h2>Projects</h2>
    {% for project in data.projects %}
        <div class="card">
            <h3>{{ project.name }}</h3>
            <p>{{ project.desc }}</p>
        </div>
    {% endfor %}

    <h2>Contact</h2>
    <div class="card">
        <p>Email: {{ data.email }}</p>
    </div>
</section>

<footer>
    <p>© 2026 {{ data.name }}</p>
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(template, data=portfolio)

if __name__ == "__main__":
    app.run(debug=True)