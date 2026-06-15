from flask import Flask, render_template, request
from vehicle_detector import detect_vehicles
from report_generator import generate_report
from database import init_db, save_case, get_all_cases
from severity import calculate_severity
from datetime_utils import get_current_datetime
import os
import cv2
import shutil

app = Flask(__name__)

# Initialize Database
init_db()

UPLOAD_FOLDER = "static/uploads"
EVIDENCE_FOLDER = "static/evidence"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def home():

    image_name = None
    result = None
    pdf_created = False

    if request.method == "POST":

        file = request.files["image"]

        if file:

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            image_name = file.filename

            # OpenCV Analysis
            img = cv2.imread(filepath)

            height, width, channels = img.shape

            # Vehicle Detection
            vehicle_counts = detect_vehicles(filepath)

            result = {
                "width": width,
                "height": height,
                "channels": channels,
                "cars": vehicle_counts["cars"],
                "bikes": vehicle_counts["bikes"],
                "trucks": vehicle_counts["trucks"],
                "buses": vehicle_counts["buses"],
                "persons": vehicle_counts["persons"]
            }

            # Risk Assessment
            score, level = calculate_severity(result)

            result["severity_score"] = score
            result["severity_level"] = level

            # Date & Time
            current_date, current_time = get_current_datetime()

            result["date"] = current_date
            result["time"] = current_time

            # Generate PDF
            generate_report(result)

            # Create unique evidence image
            evidence_name = (
                current_date.replace("-", "_")
                + "_"
                + current_time.replace(":", "_")
                + ".jpg"
            )

            evidence_path = os.path.join(
                EVIDENCE_FOLDER,
                evidence_name
            )

            shutil.copy(
                "static/uploads/detected.jpg",
                evidence_path
            )

            # Save Case
            save_case(
                result,
                current_date,
                current_time,
                evidence_name
            )

            pdf_created = True

    return render_template(
        "index.html",
        image_name=image_name,
        result=result,
        pdf_created=pdf_created
    )


@app.route("/cases")
def cases():

    all_cases = get_all_cases()

    return render_template(
        "cases.html",
        cases=all_cases
    )


if __name__ == "__main__":
    app.run(debug=True)