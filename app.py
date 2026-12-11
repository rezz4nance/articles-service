from flask import Flask, render_template, request, redirect, url_for, jsonify, abort
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///articles.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

db = SQLAlchemy(app)


class Article(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(100), default='Anonymous')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'author': self.author,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }


# ========== Web UI Routes ==========

@app.route('/')
def index():
    return redirect(url_for('list_articles'))


@app.route('/articles')
def list_articles():
    articles = Article.query.order_by(Article.created_at.desc()).all()
    return render_template('articles.html', articles=articles)


@app.route('/articles/create', methods=['GET', 'POST'])
def create_article():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        author = request.form.get('author', 'Anonymous').strip() or 'Anonymous'

        if not title or not content:
            return render_template('create.html', error='Title and content are required',
                                   title=title, content=content, author=author)

        article = Article(title=title, content=content, author=author)
        db.session.add(article)
        db.session.commit()
        return redirect(url_for('list_articles'))

    return render_template('create.html')


@app.route('/articles/<int:id>/edit', methods=['GET', 'POST'])
def edit_article(id):
    article = Article.query.get_or_404(id)

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        author = request.form.get('author', 'Anonymous').strip() or 'Anonymous'

        if not title or not content:
            return render_template('edit.html', article=article, error='Title and content are required')

        article.title = title
        article.content = content
        article.author = author
        db.session.commit()
        return redirect(url_for('list_articles'))

    return render_template('edit.html', article=article)


@app.route('/articles/<int:id>')
def view_article(id):
    article = Article.query.get_or_404(id)
    return render_template('view.html', article=article)


@app.route('/articles/<int:id>/delete', methods=['POST'])
def delete_article(id):
    article = Article.query.get_or_404(id)
    db.session.delete(article)
    db.session.commit()
    return redirect(url_for('list_articles'))


# ========== REST API Routes (Bonus) ==========

@app.route('/api/articles', methods=['GET'])
def api_list_articles():
    articles = Article.query.order_by(Article.created_at.desc()).all()
    return jsonify([a.to_dict() for a in articles])


@app.route('/api/articles', methods=['POST'])
def api_create_article():
    data = request.get_json()
    if not data or not data.get('title') or not data.get('content'):
        return jsonify({'error': 'title and content are required'}), 400

    article = Article(
        title=data['title'].strip(),
        content=data['content'].strip(),
        author=data.get('author', 'Anonymous').strip() or 'Anonymous'
    )
    db.session.add(article)
    db.session.commit()
    return jsonify(article.to_dict()), 201


@app.route('/api/articles/<int:id>', methods=['GET'])
def api_get_article(id):
    article = Article.query.get_or_404(id)
    return jsonify(article.to_dict())


@app.route('/api/articles/<int:id>', methods=['PUT', 'PATCH'])
def api_update_article(id):
    article = Article.query.get_or_404(id)
    data = request.get_json()
    if not data:
        return jsonify({'error': 'JSON body required'}), 400

    if 'title' in data:
        article.title = data['title'].strip()
    if 'content' in data:
        article.content = data['content'].strip()
    if 'author' in data:
        article.author = data['author'].strip() or 'Anonymous'

    if not article.title or not article.content:
        return jsonify({'error': 'title and content cannot be empty'}), 400

    db.session.commit()
    return jsonify(article.to_dict())


@app.route('/api/articles/<int:id>', methods=['DELETE'])
def api_delete_article(id):
    article = Article.query.get_or_404(id)
    db.session.delete(article)
    db.session.commit()
    return jsonify({'message': 'Article deleted'}), 200


# ========== Init ==========

def init_db():
    with app.app_context():
        db.create_all()
        # Seed some demo data if empty
        if Article.query.count() == 0:
            demos = [
                Article(
                    title='Welcome to Articles Service',
                    content='This is a simple mini-service for creating, viewing and editing articles.\n\nYou can use the web interface or the REST API.',
                    author='System'
                ),
                Article(
                    title='How to use the API',
                    content='GET /api/articles — list all\nPOST /api/articles — create (JSON: title, content, author)\nGET /api/articles/<id> — get one\nPUT /api/articles/<id> — update\nDELETE /api/articles/<id> — delete',
                    author='System'
                ),
            ]
            db.session.add_all(demos)
            db.session.commit()


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
