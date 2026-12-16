import json
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def load_posts():
    with open('blogposts.json', 'r', encoding='utf-8') as file:
        return json.load(file)


def save_posts(posts):
    with open('blogposts.json', 'w', encoding='utf-8') as file:
        json.dump(posts, file, indent=4, ensure_ascii=False)


def fetch_post_by_id(post_id):
    blog_posts = load_posts()
    for post in blog_posts:
        if post['id'] == post_id:
            return post
    return None


@app.route('/')
def index():
    blog_posts = load_posts()
    return render_template('index.html', posts=blog_posts)


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        blog_posts = load_posts()

        new_id = max([post['id'] for post in blog_posts], default=0) + 1

        new_post = {
            'id': new_id,
            'author': request.form.get('author'),
            'title': request.form.get('title'),
            'content': request.form.get('content'),
            'likes': 0
        }

        blog_posts.append(new_post)
        save_posts(blog_posts)

        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/like/<int:post_id>')
def like(post_id):
    blog_posts = load_posts()
    for post in blog_posts:
        if post['id'] == post_id:
            post['likes'] = post.get('likes', 0) + 1
            break
    save_posts(blog_posts)
    return redirect(url_for('index'))


@app.route('/delete/<int:post_id>')
def delete(post_id):
    blog_posts = load_posts()
    # Keep all posts except that with the ID to be deleted
    blog_posts = [post for post in blog_posts if post['id'] != post_id]
    save_posts(blog_posts)
    return redirect(url_for('index'))


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    # Fetch the blog posts from the JSON file
    post = fetch_post_by_id(post_id)
    if post is None:
        # Post not found
        return "Post not found", 404

    if request.method == 'POST':
        blog_posts = load_posts()
        for p in blog_posts:
            if p['id'] == post_id:
                p['author'] = request.form.get('author')
                p['title'] = request.form.get('title')
                p['content'] = request.form.get('content')
                break

        save_posts(blog_posts)
        return redirect(url_for('index'))

    # Else, it's a GET request
    # So display the update.html page
    return render_template('update.html', post=post)


if __name__ == '__main__':
    app.run(debug=True)