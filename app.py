import json
from flask import Flask, render_template

app = Flask(__name__)

def load_posts():
    with open('blogposts.json', 'r', encoding='utf-8') as file:
        return json.load(file)

@app.route('/')
def index():
    blog_posts = load_posts()
    return render_template('index.html', posts=blog_posts)


if __name__ == '__main__':
    app.run(debug=True)