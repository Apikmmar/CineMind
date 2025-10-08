import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lambda_functions', 'Movie'))
from addNewMovie import lambda_handler as add_movie_handler

# Sample movie data
sample_movies = [
    {
        "movieName": "The Shawshank Redemption",
        "description": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
        "genre": "Drama",
        "director": "Frank Darabont",
        "releaseDate": "1994-09-23"
    },
    {
        "movieName": "The Godfather",
        "description": "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.",
        "genre": "Crime",
        "director": "Francis Ford Coppola",
        "releaseDate": "1972-03-24"
    },
    {
        "movieName": "The Dark Knight",
        "description": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests.",
        "genre": "Action",
        "director": "Christopher Nolan",
        "releaseDate": "2008-07-18"
    },
    {
        "movieName": "Pulp Fiction",
        "description": "The lives of two mob hitmen, a boxer, a gangster and his wife intertwine in four tales of violence and redemption.",
        "genre": "Crime",
        "director": "Quentin Tarantino",
        "releaseDate": "1994-10-14"
    },
    {
        "movieName": "Forrest Gump",
        "description": "The presidencies of Kennedy and Johnson, the Vietnam War, and other historical events unfold from the perspective of an Alabama man.",
        "genre": "Drama",
        "director": "Robert Zemeckis",
        "releaseDate": "1994-07-06"
    },
    {
        "movieName": "Inception",
        "description": "A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea into a CEO's mind.",
        "genre": "Sci-Fi",
        "director": "Christopher Nolan",
        "releaseDate": "2010-07-16"
    },
    {
        "movieName": "The Matrix",
        "description": "A computer programmer is led to fight an underground war against powerful computers who have constructed his entire reality with a system called the Matrix.",
        "genre": "Sci-Fi",
        "director": "Lana Wachowski",
        "releaseDate": "1999-03-31"
    },
    {
        "movieName": "Goodfellas",
        "description": "The story of Henry Hill and his life in the mob, covering his relationship with his wife Karen Hill and his mob partners.",
        "genre": "Crime",
        "director": "Martin Scorsese",
        "releaseDate": "1990-09-21"
    },
    {
        "movieName": "Interstellar",
        "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
        "genre": "Sci-Fi",
        "director": "Christopher Nolan",
        "releaseDate": "2014-11-07"
    },
    {
        "movieName": "Parasite",
        "description": "A poor family schemes to become employed by a wealthy family and infiltrate their household by posing as unrelated, highly qualified individuals.",
        "genre": "Thriller",
        "director": "Bong Joon-ho",
        "releaseDate": "2019-05-30"
    }
]

def create_sample_data():
    """Create sample movie data using the add movie handler"""
    print("Creating sample movie data...")
    
    for i, movie in enumerate(sample_movies, 1):
        try:
            result = add_movie_handler({'arguments': movie}, None)
            
            if result.get('statusCode') == 200:
                print(f"✓ {i}. Added: {movie['movieName']}")
            else:
                print(f"✗ {i}. Failed to add: {movie['movieName']} - {result}")
                
        except Exception as e:
            print(f"✗ {i}. Error adding {movie['movieName']}: {str(e)}")
    
    print(f"\nSample data creation completed! Added {len(sample_movies)} movies.")

if __name__ == "__main__":
    create_sample_data()