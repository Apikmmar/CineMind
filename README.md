# 🎬 CineMind

A comprehensive movie management system built with Flask and AWS services. CineMind allows you to organize your movie collection, manage detailed information, and handle reviews with cloud-based storage.

## ✨ Features

- **Movie Library Management**: Add, edit, delete, and browse movies with detailed information
- **Review System**: Comprehensive movie review and rating functionality
- **Cloud Storage**: AWS DynamoDB integration for scalable data storage
- **Responsive Design**: Modern, mobile-friendly web interface
- **Sample Data**: Pre-populated with popular movies for quick testing

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Database**: AWS DynamoDB
- **Frontend**: HTML, CSS, JavaScript, Bootstrap 5
- **Cloud Services**: AWS (DynamoDB, Bedrock)
- **Deployment**: Gunicorn ready

## 📋 Prerequisites

- Python 3.7+
- AWS Account with DynamoDB access
- AWS CLI configured or environment variables set

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd CineMind
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Setup**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your AWS credentials:
   ```env
   AWS_ACCESS_KEY_ID=your_access_key_here
   AWS_SECRET_ACCESS_KEY=your_secret_key_here
   AWS_REGION=us-east-1
   MOVIE_DDB_TABLE=your_movie_table_name
   DYNAMODB_TABLE_NAME=cinemind_reviews
   BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0
   FLASK_ENV=development
   FLASK_DEBUG=True
   SECRET_KEY=your_flask_secret_key_here
   ```

4. **Set up AWS DynamoDB Tables**
   - Create a DynamoDB table for movies
   - Create a DynamoDB table for reviews (cinemind_reviews)

5. **Load Sample Data** (Optional)
   ```bash
   python sample_data/create_sample_movies.py
   ```

## 🏃‍♂️ Running the Application

### Development
```bash
python run.py
```

### Production
```bash
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
CineMind/
├── app/                          # Flask application
│   ├── routes/                   # Route handlers
│   │   ├── movieRoutes.py       # Movie-related endpoints
│   │   └── reviewRoutes.py      # Review-related endpoints
│   └── __init__.py              # App factory
├── lambda_functions/             # AWS Lambda functions
│   ├── Movie/                   # Movie operations
│   │   ├── addNewMovie.py       # Add new movie
│   │   ├── deleteMovie.py       # Delete movie
│   │   ├── editMovieDetail.py   # Edit movie details
│   │   ├── getMovieById.py      # Get specific movie
│   │   └── getMovies.py         # List all movies
│   └── Review/                  # Review operations
│       ├── getReviews.py        # Get all reviews with movie data
│       ├── prompt.py            # AI prompt handling
│       └── sendReview.py        # Review submission
├── sample_data/                 # Sample data scripts
│   └── create_sample_movies.py  # Populate sample movies
├── static/                      # Static assets
│   ├── css/                     # Stylesheets
│   └── js/                      # JavaScript files
├── templates/                   # HTML templates
│   ├── index.html              # Homepage
│   ├── movie_add.html          # Add movie form
│   ├── movie_edit.html         # Edit movie form
│   ├── movie_list.html         # Movie listing
│   ├── review_list.html        # Review listing
│   └── submit_review.html      # Submit review form
├── .env.example                # Environment variables template
├── requirements.txt            # Python dependencies
└── run.py                     # Application entry point
```

## 🎯 API Endpoints

### Movies
- `GET /movies/list` - Browse all movies
- `GET /movies` - Add new movie form
- `POST /movies` - Create new movie
- `GET /movies/<id>/edit` - Edit movie form
- `PUT /movies/<id>` - Update movie
- `DELETE /movies/<id>` - Delete movie

### Reviews
- `GET /reviews` - Submit review form
- `POST /reviews` - Submit new review
- `GET /reviews/list` - View all reviews grouped by movie

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `AWS_ACCESS_KEY_ID` | AWS access key | Yes |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key | Yes |
| `AWS_REGION` | AWS region | Yes |
| `MOVIE_DDB_TABLE` | DynamoDB table for movies | Yes |
| `REVIEW_DDB_TABLE` | DynamoDB table for reviews | Yes |
| `BEDROCK_MODEL_ID` | AWS Bedrock model ID | Optional |
| `FLASK_ENV` | Flask environment | No |
| `FLASK_DEBUG` | Enable debug mode | No |
| `SECRET_KEY` | Flask secret key | Yes |

## 📊 Sample Data

The project includes a sample data script that populates your database with 10 popular movies:

- The Shawshank Redemption
- The Godfather
- The Dark Knight
- Pulp Fiction
- Forrest Gump
- Inception
- The Matrix
- Goodfellas
- Interstellar
- Parasite

Run `python sample_data/create_sample_movies.py` to add these movies to your database.

## 🚀 Deployment

### AWS Lambda
The lambda_functions directory contains AWS Lambda-ready functions that can be deployed separately for serverless architecture.

### Traditional Hosting
Use the included Gunicorn configuration for deployment to traditional hosting platforms.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues or have questions, please open an issue in the repository.

---

**CineMind** - Your Ultimate Movie Management Experience 🎬