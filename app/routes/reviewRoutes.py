from flask import Blueprint, render_template, request, jsonify
import sys
import os
import json
from decimal import Decimal

sys.path.append('lambda_functions/Review')
sys.path.append('lambda_functions/Movie')
from getReviews import lambda_handler as get_review_handler
from sendReview import lambda_handler as send_review_handler
from getMovies import lambda_handler as get_movies_handler

review_bp = Blueprint('review', __name__)

@review_bp.route('/reviews', methods=['GET'])
def reviews():
    try:
        movies_result = get_movies_handler({}, None)
        movies = []
        
        if movies_result['statusCode'] == 200:
            movies = json.loads(movies_result['body'])
        
        return render_template('submit_review.html', movies=movies)
    except Exception as e:
        return render_template('submit_review.html', movies=[])

@review_bp.route('/reviews', methods=['POST'])
def submit_review():
    try:
        data = request.get_json()
        
        event = {
            'arguments': {
                'movie_id': data.get('movie_id'),
                'user_review': data.get('user_review')
            }
        }
        
        result = send_review_handler(event, None)
        
        if result['statusCode'] == 200:
            return jsonify({"message": "Review submitted successfully"})
        else:
            error_body = json.loads(result['body']) if result.get('body') else {}
            return jsonify({"error": error_body.get('error', 'Failed to submit review')}), 500
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@review_bp.route('/reviews/list', methods=['GET'])
def get_reviews():
    try:
        result = get_review_handler({}, None)
        
        if result['statusCode'] == 200:
            reviews_list = json.loads(result['body'])
            
            # Group reviews by movie_id
            reviews_by_movie = {}
            for review in reviews_list:
                movie_id = review.get('movie_id')
                if movie_id not in reviews_by_movie:
                    reviews_by_movie[movie_id] = {
                        'movie_name': review.get('movie_name', 'Unknown Movie'),
                        'year': review.get('year', 'Unknown'),
                        'reviews': []
                    }
                reviews_by_movie[movie_id]['reviews'].append(review)
            
            return render_template('review_list.html', reviews_by_movie=reviews_by_movie)
        else:
            return render_template('review_list.html', reviews_by_movie={})
            
    except Exception as e:
        return render_template('review_list.html', reviews_by_movie={})