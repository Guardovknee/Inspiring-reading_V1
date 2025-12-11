# Students Portal

A modern, full-stack web application for managing student information, courses, and assignments. Built with Django and Tailwind CSS.

## Features

- **Role-Based Access Control**: Separate views for Students, Teachers, and Admins.
- **Dashboard**: Overview of enrolled courses and upcoming deadlines.
- **Course Management**: View course details and assignments.
- **Modern UI**: Fully responsive interface built with Tailwind CSS.

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js & npm

### Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Node.js dependencies (for Tailwind CSS):**
   ```bash
   npm install
   ```

3. **Apply Database Migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Generate CSS:**
   ```bash
   npm run build:css
   ```

5. **(Optional) Populate with Demo Data:**
   ```bash
   python populate_data.py
   ```
   This will create:
   - Student: `student` / `password123`
   - Teacher: `teacher` / `password123`
   - Admin: `admin` / `password123`

6. **Run the Server:**
   ```bash
   python manage.py runserver
   ```

## Development

To watch for CSS changes during development:
```bash
npm run watch:css
```
