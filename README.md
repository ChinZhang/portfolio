## Portfolio

A personal portfolio website showcasing my personality, experiences, and projects. Built as a single-page application with Django and Bootstrap featuring light/dark mode, interactive project modals, and a contact form with reCAPTCHA integration.

**Live Site:** [https://chinzhang-portfolio.fly.dev](https://chinzhang-portfolio.fly.dev)

### Built With

* Django 4.2
* Bootstrap 4.5
* HTML / CSS / JavaScript
* SQLite
* Gunicorn
* Docker
* Fly.io

### Features

* Light/dark mode toggle with localStorage persistence
* Responsive single-page layout with smooth scrolling
* Project showcase with image galleries and detail modals
* Professional experience timeline
* Contact form with Google reCAPTCHA v2 and SendGrid email integration
* Resume viewer modal
* Django admin panel for managing content

## Getting Started

To get a local copy up and running follow these steps. Note that some secret keys (reCAPTCHA, SendGrid, etc.) are not included for security reasons, so certain features may not work locally.

### Prerequisites

* [Python 3.13+](https://www.python.org/)

### Installation

1. Clone the repo
   ```sh
   git clone https://github.com/ChinZhang/portfolio.git
   ```
2. Create and activate a virtual environment
   ```sh
   cd portfolio/
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies
   ```sh
   python -m pip install -r requirements.txt
   ```
4. Set up environment variables by creating a `.env` file in the project root with the required keys (SECRET_KEY, reCAPTCHA keys, email credentials, etc.)

5. Run migrations and load data
   ```sh
   python manage.py migrate
   python manage.py load_data
   ```
6. Collect static files and start the server
   ```sh
   python manage.py collectstatic --noinput
   python manage.py runserver
   ```

### Deployment

The project is containerized with Docker and deployed on [Fly.io](https://fly.io/).

```sh
fly deploy
```
