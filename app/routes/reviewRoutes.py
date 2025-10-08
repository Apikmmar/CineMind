from flask import Blueprint

review_bp = Blueprint('review', __name__)

@review_bp.route('/reviews')
def reviews():
    return "Reviews page - Coming soon!"