 🚔 AI Accident Forensics & Evidence Management System

 📌 Overview

An AI-powered accident investigation system that analyzes accident scene images using Computer Vision and Object Detection.

The system detects vehicles and people, generates forensic reports, stores case records in a database, and maintains an evidence archive for future investigation.



 🚀 Features

- Vehicle Detection using YOLOv8
- Person Detection
- Accident Evidence Archive
- PDF Report Generation
- Case History Management
- SQLite Database Storage
- Date & Time Tracking
- Risk Assessment System
- Evidence Viewer



 🛠 Technologies Used

 Frontend
- HTML
- CSS

 Backend
- Python
- Flask

 Computer Vision & AI
- OpenCV
- YOLOv8 (Ultralytics)

 Database
- SQLite

 Reporting
- ReportLab



 📊 Workflow

User Uploads Image

↓

YOLOv8 Detects Vehicles & Persons

↓

OpenCV Processes Image

↓

Risk Assessment Generated

↓

PDF Report Generated

↓

Case Stored in Database

↓

Evidence Archived

↓

Case Available in Dashboard



 📂 Project Structure

AI_Accidents_Forensics/

├── app.py

├── database.py

├── vehicle_detector.py

├── severity.py

├── report_generator.py

├── datetime_utils.py

├── templates/

│ ├── index.html

│ └── cases.html

├── static/

│ ├── uploads/

│ └── evidence/

└── README.md



 🎯 Future Improvements

- Vehicle Damage Detection
- Collision Analysis
- Search Cases
- Dashboard Statistics
- Cloud Deployment
- Accident Reconstruction



 👨‍💻 Author

Prasanna Sikdar