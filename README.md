# ACEest Gym Management System

## v3.0.0 - Final release of ACEest fitness management platform
- Implemented user authentication with role-based access control and logout
- Added client profile management (add and load clients)
- Implemented membership status checking for clients
- Add Workout with with date, type, duration, and notes
- Added unit tests for core functionality

## Project Overview

This is a Flask-based web application for managing clients at ACEest Functional Fitness & Gym. The application includes user authentication, client management, membership tracking, and workout logging. It demonstrates basic DevOps practices including version control, testing, containerization, and CI/CD.

## Technologies Used

- **Flask**: Web framework for Python
- **SQLite**: Database for storing users, clients, progress, and workouts
- **Python 3.10**: Programming language
- **Docker**: Containerization platform
- **pytest**: Unit testing framework
- **GitHub Actions**: Continuous Integration

## Features

- User authentication with role-based access
- Client profile management (add/load clients)
- Membership status checking
- Workout logging with date, type, duration, and notes
- Responsive web interface with custom styling
- Containerized deployment with Docker
- Unit tests for core functionality

## How to Run the Flask App Locally

1. Ensure Python 3.10 is installed.
2. Clone the repository.
3. Navigate to the project directory.
4. Install dependencies: `pip install -r requirements.txt`
5. Run the app: `python app.py`
6. Open a browser and go to `http://localhost:5001`
7. Login with username: admin, password: admin

## How to Run with Docker

1. Ensure Docker is installed and running.
2. Clone the repository.
3. Navigate to the project directory.
4. Build the Docker image: `docker build -t aceest-gym .`
5. Run the container: `docker run -p 5001:5001 aceest-gym`
6. Open a browser and go to `http://localhost:5001`

The application will be accessible at `http://localhost:5001` with the same functionality as the local setup.

## How to Run Tests Manually

1. Install dependencies: `pip install -r requirements.txt`
2. Run pytest from the project root: `python3 -m pytest`
3. Tests will verify the app functionality, including:
   - Login functionality
   - Dashboard access
   - Client and workout management
   - Correct workout and diet information is displayed
   - Static CSS files are served properly

## Service Endpoints

### Authentication Endpoints

GET/POST - `/login` - User login page and authentication
GET - `/logout` - User logout - clears session

### Client Management Endpoints

GET - `/` - Dashboard with client list and summary
POST - `/add_client` - Add a new client
POST - `/load_client` - Load/select a client to view details

### Membership Endpoint

POST - `/check_membership` - View membership status for selected client

### Workout Endpoints

GET/POST - `/add_workout` - Add a new workout for the selected client

### Request Parameters

**POST /login**
- `username`: Username (string)
- `password`: Password (string)

**POST /add_client**
- `name`: Client name (string, required)

**POST /load_client**
- `client`: Client name (string, required)

**GET/POST /add_workout**
- `date`: Workout date in YYYY-MM-DD format (string, required)
- `workout_type`: Type of workout - Strength, Hypertrophy, Cardio, or Mobility (string, required)
- `duration`: Duration in minutes (integer, required)
- `notes`: Additional notes (string, optional)


### Default Credentials

For development and testing purposes, use the following default credentials:
- **Username**: `admin`
- **Password**: `admin`

## Project Structure

```
aceest-gym
├── app.py                    # Flask application with routes and database
├── requirements.txt          # Python dependencies
├── Dockerfile                # Container configuration
├── README.md                 # Project documentation
├── templates/                # HTML templates
│   ├── login.html           # Login page template
│   ├── dashboard.html       # Main dashboard with client list and summary
│   ├── add_workout.html     # Workout form template
│   └── membership.html      # Membership status template
├── static/                   # Static assets
│   └── style.css            # Styling for the web interface
├── tests/                    # Test suite
│   └── test_app.py          # Unit tests for all endpoints
└── .github/                  # GitHub configuration
    └── workflows/
        └── main.yml         # CI/CD pipeline configuration
```

## Explanation of GitHub Actions Pipeline

The GitHub Actions workflow (`.github/workflows/main.yml`) runs on every push and pull request. It performs the following stages:

1. **Checkout repository**: Retrieves the latest code.
2. **Setup Python**: Installs Python 3.10.
3. **Install dependencies**: Installs required packages from `requirements.txt`.
4. **Run pytest**: Executes unit tests to ensure code quality.
5. **Build Docker image**: Creates a Docker image to verify containerization works.

This ensures that code changes are automatically tested and can be containerized.

## Explanation of Jenkins Build Process

Jenkins can be configured to automate the build process:

1. **Pull the project from GitHub**: Use the Git plugin to clone the repository.
2. **Install dependencies**: Run `pip install -r requirements.txt` in a build step.
3. **Run tests**: Execute `pytest` to validate the application.
4. **Build the Docker image**: Run `docker build -t aceest-gym .` to create the container image.