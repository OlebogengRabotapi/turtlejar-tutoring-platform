
# Turtlejar Tutoring Platform

A Django-based web application for booking tutoring sessions with qualified tutors.

## Features

- User-friendly interface for booking tutoring sessions
- Tutor selection and subject specification
- Session scheduling with date and time
- Notes and additional information for bookings
- Dashboard for managing sessions
- Responsive design for mobile and desktop

## Technologies Used

- **Backend**: Django 5.2.1
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3
- **Styling**: Custom CSS with responsive design

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/olebogeng-rabotapi/turtlejar-tutoring.git
   cd turtlejar-tutoring
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser (optional):
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Open your browser and navigate to `http://127.0.0.1:8000/`

## Usage

1. **Dashboard**: View the welcome page and navigate to different sections.
2. **Book a Tutor**: Fill out the booking form with subject, tutor, time, and notes.
3. **Confirm Booking**: Review booking details and confirm the session.
4. **My Sessions**: View all your booked tutoring sessions.

## Project Structure

```
turtlejar_project/
├── db.sqlite3
├── manage.py
├── turtlejar_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── tutoring/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   └── ...
    ├── static/
    │   └── tutoring/
    │       └── css/
    │           └── style.css
    └── templates/
        └── tutoring/
            ├── base.html
            ├── dashboard.html
            ├── book_tutor.html
            ├── confirm_booking.html
            └── my_sessions.html
```

## Models

- **Tutor**: Represents a tutor with name, subject, and available times.
- **Booking**: Represents a booking with student, tutor, subject, time, and notes.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

For questions or support, please open an issue on GitHub.
