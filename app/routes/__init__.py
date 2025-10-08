from .movieRoutes import movie_bp
from .reviewRoutes import review_bp

def register_routes(app):
    app.register_blueprint(movie_bp)
    app.register_blueprint(review_bp)