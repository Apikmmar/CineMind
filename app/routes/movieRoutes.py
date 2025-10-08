from flask import Blueprint, request, jsonify, render_template
import boto3
import json
import uuid
import os
import sys
from dotenv import load_dotenv

load_dotenv()

sys.path.append('lambda_functions/Movie')
from addNewMovie import lambda_handler as add_movie_handler
from editMovieDetail import lambda_handler as edit_movie_handler  
from deleteMovie import lambda_handler as delete_movie_handler
from getMovies import lambda_handler as get_movies_handler
from getMovieById import lambda_handler as get_movie_handler

movie_bp = Blueprint('movie', __name__)

@movie_bp.route('/')
def home():
    return render_template('index.html')

@movie_bp.route('/movies')
def movie_management():
    return render_template('movie_add.html')

@movie_bp.route('/movies/add')
def add_movie():
    return render_template('movie_add.html')

@movie_bp.route('/movies/list')
def movie_list():
    return render_template('movie_list.html')

@movie_bp.route('/movies/edit/<movie_id>')
def movie_edit(movie_id):
    return render_template('movie_edit.html', movie_id=movie_id)

@movie_bp.route('/api/movies', methods=['GET'])
def get_movies():
    try:
        result = get_movies_handler({}, None)
        
        if result.get('statusCode') == 200:
            movies = json.loads(result.get('body', '[]'))
            return jsonify(movies), 200
        else:
            return jsonify([]), 200
            
    except Exception as e:
        return jsonify([]), 200

@movie_bp.route('/api/movies/<movie_id>', methods=['GET'])
def get_movie(movie_id):
    try:
        result = get_movie_handler({'arguments': {'movie_id': movie_id}}, None)
        
        if result.get('statusCode') == 200:
            movie = json.loads(result.get('body', '{}'))
            return jsonify(movie), 200
        else:
            error_body = json.loads(result.get('body', '{}'))
            return jsonify({'error': error_body.get('error', 'Movie not found')}), result.get('statusCode', 404)
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@movie_bp.route('/api/movies', methods=['POST'])
def create_movie():
    try:
        data = request.get_json()
        
        result = add_movie_handler({'arguments': data}, None)
        
        if result.get('statusCode') == 200:
            return jsonify({'message': 'Movie created successfully'}), 200
        else:
            error_body = json.loads(result.get('body', '{}'))
            return jsonify({'error': error_body.get('error', 'Unknown error')}), result.get('statusCode', 500)
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@movie_bp.route('/api/movies/<movie_id>', methods=['PUT'])
def update_movie(movie_id):
    try:
        data = request.get_json()
        data['movieId'] = movie_id
        
        result = edit_movie_handler({'arguments': data}, None)
        
        if result.get('statusCode') == 200:
            return jsonify({'message': 'Movie updated successfully'}), 200
        else:
            error_body = json.loads(result.get('body', '{}'))
            return jsonify({'error': error_body.get('error', 'Unknown error')}), result.get('statusCode', 500)
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@movie_bp.route('/api/movies/<movie_id>', methods=['DELETE'])
def delete_movie(movie_id):
    try:
        result = delete_movie_handler({'arguments': {'movieId': movie_id}}, None)
        
        if result.get('statusCode') == 200:
            return jsonify({'message': 'Movie deleted successfully'}), 200
        else:
            error_body = json.loads(result.get('body', '{}'))
            return jsonify({'error': error_body.get('error', 'Unknown error')}), result.get('statusCode', 500)
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500