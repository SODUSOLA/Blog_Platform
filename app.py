from flask import Flask, render_template, request, abort, jsonify

app = Flask(__name__)

posts = [
    {
        "id": 1,
        "title": "Getting Started with Python",
        "category": "Tech",
        "summary": "A beginner-friendly introduction to Python and why it’s one of the most popular programming languages today.",
        "content": (
            "Python is one of the most widely used programming languages in the world, known for its simplicity and readability. "
            "It is often recommended as a first language because it allows beginners to focus on problem-solving rather than complex syntax.\n\n"
            "Python is used in many fields including web development, data analysis, machine learning, automation, and game development. "
            "Frameworks like Flask and Django make it easy to build web applications, while libraries like NumPy and Pandas power data science workflows.\n\n"
            "If you are new to programming, starting with Python gives you a strong foundation that can easily transfer to other languages later on."
        )
    },
    {
        "id": 2,
        "title": "Healthy Living Tips for Developers",
        "category": "Lifestyle",
        "summary": "Practical wellness tips to help developers stay healthy while coding for long hours.",
        "content": (
            "Developers often spend long hours sitting in front of screens, which can take a toll on physical and mental health. "
            "Maintaining a healthy lifestyle is essential for long-term productivity and well-being.\n\n"
            "Simple habits such as taking short breaks, stretching, staying hydrated, and maintaining proper posture can significantly improve comfort. "
            "Regular exercise and balanced meals also help boost energy levels and focus.\n\n"
            "Remember, writing good code is important, but taking care of your body and mind is just as critical for sustainable growth in your career."
        )
    },
    {
        "id": 3,
        "title": "Flask for Beginners",
        "category": "Tech",
        "summary": "An introduction to Flask and how it helps you build lightweight web applications with Python.",
        "content": (
            "Flask is a micro web framework written in Python that is designed to be simple and flexible. "
            "Unlike larger frameworks, Flask gives you control over how your application is structured.\n\n"
            "With Flask, you can easily define routes, render templates using Jinja2, and serve static files such as CSS and images. "
            "This makes it a great choice for small projects, APIs, and learning how web applications work.\n\n"
            "As your project grows, Flask allows you to add extensions for databases, authentication, and more, without forcing unnecessary complexity."
        )
    },
    {
        "id": 4,
        "title": "Understanding Backend Development",
        "category": "Tech",
        "summary": "A clear explanation of what backend development is and why it matters in modern applications.",
        "content": (
            "Backend development focuses on the server-side logic of an application. It handles data storage, business rules, "
            "authentication, and communication between the frontend and the database.\n\n"
            "Popular backend technologies include Python, Node.js, Java, and PHP, often paired with frameworks such as Flask, Django, or Express. "
            "Databases like PostgreSQL and MongoDB are commonly used to store application data.\n\n"
            "A strong backend ensures that applications are secure, scalable, and reliable, making it a critical part of any software system."
        )
    },
    {
        "id": 5,
        "title": "Building Better Coding Habits",
        "category": "Lifestyle",
        "summary": "Small daily habits that can greatly improve your coding skills and confidence.",
        "content": (
            "Becoming a better developer is not just about learning new technologies, but also about building consistent habits. "
            "Writing code regularly helps reinforce concepts and improve problem-solving skills.\n\n"
            "Reading documentation, reviewing other people’s code, and practicing with small projects are effective ways to grow. "
            "Keeping a learning journal or notes can also help track progress and reflect on challenges.\n\n"
            "Over time, these habits compound and lead to noticeable improvement in both code quality and confidence."
        )
    },
    {
        "id": 6,
        "title": "Why REST APIs Matter",
        "category": "Tech",
        "summary": "An overview of REST APIs and their role in modern web and mobile applications.",
        "content": (
            "REST APIs allow different software systems to communicate with each other over the internet. "
            "They provide a standard way to request and exchange data using HTTP methods like GET, POST, PUT, and DELETE.\n\n"
            "Most modern web and mobile applications rely on APIs to fetch data from servers. "
            "This separation makes applications more flexible and easier to maintain.\n\n"
            "Understanding how REST APIs work is essential for backend developers and helps frontend developers integrate data smoothly."
        )
    },
    {
        "id": 7,
        "title": "Managing Time as a Student Developer",
        "category": "Lifestyle",
        "summary": "Tips for balancing school, personal life, and learning software development.",
        "content": (
            "Balancing academics and software development can be challenging, especially for students. "
            "Effective time management helps reduce stress and improves overall performance.\n\n"
            "Creating a simple schedule, setting realistic goals, and prioritizing important tasks can make a big difference. "
            "Using tools like task lists or calendars helps keep track of deadlines.\n\n"
            "Consistency is more important than intensity. Even short daily study sessions can lead to long-term growth."
        )
    },
    {
        "id": 8,
        "title": "Introduction to Databases",
        "category": "Tech",
        "summary": "Learn what databases are and why they are essential for most applications.",
        "content": (
            "Databases are used to store, organize, and retrieve data efficiently. "
            "They play a crucial role in almost every application, from blogs to large enterprise systems.\n\n"
            "Relational databases like MySQL and PostgreSQL use tables and structured schemas, while NoSQL databases like MongoDB "
            "offer more flexibility for unstructured data.\n\n"
            "Understanding the basics of databases helps developers design applications that are reliable and scalable."
        )
    },
    {
        "id": 9,
        "title": "Staying Motivated While Learning to Code",
        "category": "Lifestyle",
        "summary": "How to stay motivated and avoid burnout during your programming journey.",
        "content": (
            "Learning to code can sometimes feel overwhelming, especially when progress seems slow. "
            "Staying motivated requires patience and realistic expectations.\n\n"
            "Breaking large goals into smaller milestones makes learning more manageable. "
            "Celebrating small wins helps maintain momentum.\n\n"
            "Remember that every developer started as a beginner, and persistence is often the key to success."
        )
    },
    {
        "id": 10,
        "title": "Deploying Your First Flask App",
        "category": "Tech",
        "summary": "An overview of what it takes to deploy a Flask application to the web.",
        "content": (
            "Deploying a Flask application allows others to access it over the internet. "
            "This step turns a local project into a real-world application.\n\n"
            "Common deployment platforms include Render, Railway, and traditional VPS providers. "
            "The process usually involves configuring environment variables, setting up a production server, and connecting a database.\n\n"
            "Deployment is a valuable skill that helps developers understand how applications run in production environments."
        )
    }
]

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/blog")
def blog():
    return render_template("blog.html", posts=posts)


@app.route("/category/<category_name>")
def category(category_name):
    filtered_posts = [
        post for post in posts
        if post["category"].lower() == category_name.lower()
    ]
    if not filtered_posts:
        abort(404)
    return render_template(
        "category.html",
        posts=filtered_posts,
        category=category_name
    )


@app.route("/post/<int:post_id>")
def post(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    if not post:
        abort(404)
    return render_template("post.html", post=post)


@app.route("/search")
def search():
    query = request.args.get("q", "").lower()
    
    if not query:
        return jsonify([])
    
    results = [
        {
            "id": post["id"],
            "title": post["title"],
            "summary": post["summary"],
            "category": post["category"]
        }
        for post in posts
        if query in post["title"].lower() or query in post["content"].lower()
        ]
    
    return jsonify(results)
    
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
