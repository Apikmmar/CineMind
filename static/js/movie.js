// Utility Functions
function showAlert(message, type = 'success') {
    const alertContainer = document.getElementById('alertContainer');
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show fade-in`;
    alert.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    alertContainer.innerHTML = '';
    alertContainer.appendChild(alert);
    
    setTimeout(() => {
        alert.remove();
    }, 5000);
}

document.addEventListener('DOMContentLoaded', function() {
    // Movie Add Form Handler
    const createForm = document.getElementById('createMovieForm');
    if (createForm) {
        createForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const formData = {
                movieName: document.getElementById('createMovieName').value,
                description: document.getElementById('createDescription').value,
                genre: document.getElementById('createGenre').value,
                director: document.getElementById('createDirector').value,
                releaseDate: document.getElementById('createReleaseDate').value
            };
            
            try {
                const response = await fetch('/api/movies', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(formData)
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    showAlert('Movie created successfully! Redirecting to movie list...', 'success');
                    document.getElementById('createMovieForm').reset();
                    setTimeout(() => {
                        window.location.href = '/movies/list';
                    }, 2000);
                } else {
                    showAlert(result.error || 'Failed to create movie', 'danger');
                }
            } catch (error) {
                showAlert('Error creating movie: ' + error.message, 'danger');
            }
        });
    }

    // Movie List Loader
    if (document.getElementById('movieList')) {
        loadMovies();
    }
});

// Movie List Functions
async function loadMovies() {
    try {
        const response = await fetch('/api/movies');
        const movies = await response.json();
        
        const loadingSpinner = document.getElementById('loadingSpinner');
        const movieList = document.getElementById('movieList');
        const noMovies = document.getElementById('noMovies');
        
        loadingSpinner.style.display = 'none';
        
        if (movies.length === 0) {
            noMovies.style.display = 'block';
        } else {
            movieList.style.display = 'flex';
            displayMovies(movies);
        }
    } catch (error) {
        console.error('Error loading movies:', error);
        document.getElementById('loadingSpinner').style.display = 'none';
        document.getElementById('noMovies').innerHTML = '<p class="text-danger">Error loading movies</p>';
        document.getElementById('noMovies').style.display = 'block';
    }
}

function displayMovies(movies) {
    const movieList = document.getElementById('movieList');
    movieList.innerHTML = '';
    
    movies.forEach((movie, index) => {
        const movieCard = createMovieCard(movie);
        // Add staggered animation delay
        movieCard.style.animationDelay = `${index * 0.1}s`;
        movieList.appendChild(movieCard);
    });
}

function createMovieCard(movie) {
    const col = document.createElement('div');
    col.className = 'col-md-6 col-lg-4 mb-4';
    
    // Get genre emoji
    const genreEmojis = {
        'Action': '🎬',
        'Adventure': '🏔️',
        'Comedy': '😂',
        'Drama': '🎭',
        'Fantasy': '✨',
        'Horror': '👻',
        'Mystery': '🕵️',
        'Romance': '❤️',
        'Sci-Fi': '🚀',
        'Thriller': '🔪',
        'Documentary': '📹',
        'Animation': '🎨'
    };
    
    const genreEmoji = genreEmojis[movie.genre] || '🎬';
    
    col.innerHTML = `
        <div class="card movie-card h-100 fade-in" onclick="editMovie('${movie.movie_id}')">
            <div class="movie-info">
                <div class="movie-title">
                    <i class="fas fa-film me-2 text-primary"></i>${movie.movieName}
                </div>
                <div class="movie-meta mb-2">
                    <span class="badge bg-primary me-2">
                        ${genreEmoji} ${movie.genre}
                    </span>
                </div>
                <div class="movie-meta">
                    <i class="fas fa-user-tie me-1"></i>
                    <strong>Director:</strong> ${movie.director}
                </div>
                <div class="movie-meta mb-3">
                    <i class="fas fa-calendar-alt me-1"></i>
                    <strong>Released:</strong> ${new Date(movie.releaseDate).toLocaleDateString()}
                </div>
                <div class="movie-description">${movie.description}</div>
                <div class="mt-3 text-end">
                    <small class="text-muted">
                        <i class="fas fa-edit me-1"></i>Click to edit
                    </small>
                </div>
            </div>
        </div>
    `;
    
    return col;
}

function editMovie(movieId) {
    window.location.href = `/movies/edit/${movieId}`;
}

// Movie Edit Functions
if (document.getElementById('movieId')) {
    const movieId = document.getElementById('movieId').value;
    loadMovieDetails(movieId);
    
    const editForm = document.getElementById('editMovieForm');
    if (editForm) {
        editForm.addEventListener('submit', handleUpdateMovie);
    }
    
    const deleteBtn = document.getElementById('deleteBtn');
    if (deleteBtn) {
        deleteBtn.addEventListener('click', handleDeleteMovie);
    }
}

async function loadMovieDetails(movieId) {
    try {
        const response = await fetch(`/api/movies/${movieId}`);
        const movie = await response.json();
        
        if (response.ok) {
            populateForm(movie);
        } else {
            showAlert('Error loading movie details', 'danger');
        }
    } catch (error) {
        showAlert('Error loading movie details: ' + error.message, 'danger');
    }
}

function populateForm(movie) {
    document.getElementById('movieName').value = movie.movieName || '';
    document.getElementById('description').value = movie.description || '';
    document.getElementById('genre').value = movie.genre || '';
    document.getElementById('director').value = movie.director || '';
    document.getElementById('releaseDate').value = movie.releaseDate || '';
}

async function handleUpdateMovie(e) {
    e.preventDefault();
    
    const movieId = document.getElementById('movieId').value;
    const formData = {
        movieName: document.getElementById('movieName').value,
        description: document.getElementById('description').value,
        genre: document.getElementById('genre').value,
        director: document.getElementById('director').value,
        releaseDate: document.getElementById('releaseDate').value
    };
    
    try {
        const response = await fetch(`/api/movies/${movieId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const result = await response.json();
        
        if (response.ok) {
            showAlert('Movie updated successfully!', 'success');
        } else {
            showAlert(result.error || 'Failed to update movie', 'danger');
        }
    } catch (error) {
        showAlert('Error updating movie: ' + error.message, 'danger');
    }
}

async function handleDeleteMovie() {
    if (!confirm('Are you sure you want to delete this movie? This action cannot be undone and will also delete all reviews for this movie.')) {
        return;
    }
    
    const movieId = document.getElementById('movieId').value;
    
    try {
        const response = await fetch(`/api/movies/${movieId}`, {
            method: 'DELETE'
        });
        
        const result = await response.json();
        
        if (response.ok) {
            showAlert('Movie deleted successfully!', 'success');
            setTimeout(() => {
                window.location.href = '/movies/list';
            }, 2000);
        } else {
            showAlert(result.error || 'Failed to delete movie', 'danger');
        }
    } catch (error) {
        showAlert('Error deleting movie: ' + error.message, 'danger');
    }
}