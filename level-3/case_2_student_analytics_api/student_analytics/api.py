"""Flask API for Student Analytics."""

from flask import Flask, jsonify, request

from .models import ValidationError
from .service import StudentService

app = Flask(__name__)
service = StudentService()


@app.get("/students")
def get_students():
    return jsonify(service.list_students()), 200


@app.get("/students/statistics")
def get_statistics():
    try:
        statistics = service.get_statistics()
        return jsonify(statistics), 200
    except ValidationError as error:
        return jsonify({"error": str(error)}), 400


@app.get("/students/<name>")
def get_student(name):
    try:
        student = service.get_student(name)
        return jsonify(student), 200
    except LookupError as error:
        return jsonify({"error": str(error)}), 404


@app.post("/students")
def create_student():
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"error": "Invalid or missing JSON body."}), 400

    try:
        student = service.add_student(data)
        return jsonify(student), 201
    except ValidationError as error:
        return jsonify({"error": str(error)}), 400
    except ValueError as error:
        return jsonify({"error": str(error)}), 409