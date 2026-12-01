"""Entry point untuk Student Analytics API."""

from student_analytics.api import app

if __name__ == "__main__":
    app.run(debug=True)