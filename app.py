from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

# Create Flask application
app = Flask(__name__)

# File where courses will be stored
FILE_NAME = "courses.json"

# Allowed status values
VALID_STATUS = ["Not Started", "In Progress", "Completed"]


# ---------------------------------------------------------
# Helper Function: Ensure JSON file exists
# ---------------------------------------------------------
def ensure_file_exists():
    """
    Creates courses.json if it doesn't exist.
    Initializes it with an empty list.
    """
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)


# ---------------------------------------------------------
# Helper Function: Read courses from JSON file
# ---------------------------------------------------------
def read_courses():
    """
    Reads and returns all courses from courses.json.
    Handles file read errors.
    """
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except Exception as e:
        raise Exception(f"Error reading file: {str(e)}")


# ---------------------------------------------------------
# Helper Function: Write courses to JSON file
# ---------------------------------------------------------
def write_courses(courses):
    """
    Writes the updated course list back to courses.json.
    """
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(courses, file, indent=4)
    except Exception as e:
        raise Exception(f"Error writing file: {str(e)}")


# ---------------------------------------------------------
# Helper Function: Generate next course ID
# ---------------------------------------------------------
def generate_id(courses):
    """
    Generates a new course ID.
    IDs start from 1 and increment.
    """
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


# ---------------------------------------------------------
# Helper Function: Validate course input
# ---------------------------------------------------------
def validate_course(data):
    """
    Validates incoming course data.
    Ensures required fields exist and status is valid.
    """

    required_fields = ["name", "description", "target_date", "status"]

    # Check for missing fields
    for field in required_fields:
        if field not in data:
            return f"Missing required field: {field}"

    # Validate status value
    if data["status"] not in VALID_STATUS:
        return "Invalid status value"

    # Validate date format
    try:
        datetime.strptime(data["target_date"], "%Y-%m-%d")
    except ValueError:
        return "Invalid date format. Use YYYY-MM-DD"

    return None


# Ensure the JSON file exists when the app starts
ensure_file_exists()


# =========================================================
# POST /api/courses
# Add a new course
# =========================================================
@app.route("/api/courses", methods=["POST"])
def add_course():

    data = request.get_json()

    # Validate input
    error = validate_course(data)
    if error:
        return jsonify({"error": error}), 400

    try:
        courses = read_courses()

        new_course = {
            "id": generate_id(courses),
            "name": data["name"],
            "description": data["description"],
            "target_date": data["target_date"],
            "status": data["status"],
            "created_at": datetime.utcnow().isoformat(),
        }

        courses.append(new_course)
        write_courses(courses)

        return jsonify(new_course), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================================================
# GET /api/courses
# Get all courses
# =========================================================
@app.route("/api/courses", methods=["GET"])
def get_courses():

    try:
        courses = read_courses()
        return jsonify(courses)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================================================
# GET /api/courses/<id>
# Get one course
# =========================================================
@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):

    try:
        courses = read_courses()

        for course in courses:
            if course["id"] == course_id:
                return jsonify(course)

        return jsonify({"error": "Course not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================================================
# PUT /api/courses/<id>
# Update a course
# =========================================================
@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):

    data = request.get_json()

    # Validate input
    error = validate_course(data)
    if error:
        return jsonify({"error": error}), 400

    try:
        courses = read_courses()

        for course in courses:

            if course["id"] == course_id:

                # Update course fields
                course["name"] = data["name"]
                course["description"] = data["description"]
                course["target_date"] = data["target_date"]
                course["status"] = data["status"]

                write_courses(courses)

                return jsonify(course)

        return jsonify({"error": "Course not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================================================
# DELETE /api/courses/<id>
# Delete a course
# =========================================================
@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):

    try:
        courses = read_courses()

        for course in courses:
            if course["id"] == course_id:
                courses.remove(course)

                write_courses(courses)

                return jsonify({"message": "Course deleted successfully"})

        return jsonify({"error": "Course not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------------------------------------------------
# Run Flask app
# ---------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
