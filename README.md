# SnapClass

SnapClass is an AI-assisted classroom attendance application for teachers and students. It supports subject management, student enrollment, face-based attendance, voice-based attendance, and attendance records.

## Live Demos

- **Attendance Application:** [Open SnapClass](https://snapclass-main-sc-hv.streamlit.app/)
- **Product Landing Page:** [Visit SnapClass Website](https://sc-landing-page-seven-lilac.vercel.app/)

## Repository

[Himanshu-verma121/snapclass-main](https://github.com/Himanshu-verma121/snapclass-main)

## Features

### Teacher

- Create and manage subjects.
- Enroll students and share subject codes.
- Upload classroom photos for face-based attendance.
- Use the voice attendance workflow.
- Review attendance records.

### Student

- Access the student login and dashboard.
- Register and sign in using the face-based flow.
- Join a subject using a shared class code.
- View enrolled subjects and attendance statistics.

### AI-assisted attendance

- Face embeddings are generated with dlib and used with an SVM classifier.
- Face embeddings are cached and the classifier is trained using enrolled student records.
- Voice embeddings are generated with Resemblyzer for speaker-based attendance.

## Screenshots

### Role selection

![Role selection](docs/images/snapclass-role-selection.png)

### Face login

![Face login](docs/images/snapclass-face-login.png)

### Student subjects

![Student subjects](docs/images/snapclass-student-subjects.png)

### Subject enrollment

![Subject enrollment](docs/images/snapclass-enroll-subject.png)

### Password login

![Password login](docs/images/snapclass-password-login.png)

### Teacher registration

![Teacher registration](docs/images/snapclass-teacher-registration.png)

### Attendance home

![Attendance home](docs/images/snapclass-home-attendance.png)

### Photo enrollment

![Photo enrollment](docs/images/snapclass-photo-enrollment.png)

### Photo capture

![Photo capture](docs/images/snapclass-photo-capture.png)

### Enrolled photos

![Enrolled photos](docs/images/snapclass-added-photos.png)

### Attendance reports

![Attendance reports](docs/images/snapclass-attendance-reports.png)

### Voice attendance

![Voice attendance](docs/images/snapclass-voice-attendance.png)

### Teacher subjects

![Teacher subjects](docs/images/snapclass-teacher-subjects.png)

### Share class link

![Share class link](docs/images/snapclass-share-class-link.png)

### Create subject

![Create subject](docs/images/snapclass-create-subject.png)

### Attendance records

![Attendance records](docs/images/snapclass-attendance-records.png)

### Biometric student registration

![Biometric student registration](docs/images/snapclass-biometric-student-registration.png)

## Architecture

```mermaid
flowchart TD
    U[Teacher or Student] --> UI[Streamlit Application]
    UI --> DB[Supabase Records]
    UI --> FACE[Face Recognition]
    UI --> VOICE[Voice Recognition]
    FACE --> EMB[dlib Face Embeddings]
    EMB --> SVM[SVM Classifier]
    VOICE --> RES[Resemblyzer Voice Embeddings]
    DB --> ATT[Attendance Records]
    SVM --> ATT
    RES --> ATT
    ATT --> DASH[Attendance Dashboards]
```

The application uses Streamlit screens and dialogs, Supabase-backed teacher, student, and subject records, and separate face and voice processing pipelines.

## Technology Stack

| Area | Technologies |
|---|---|
| Application | Python, Streamlit |
| Database | Supabase |
| Face recognition | dlib, face embeddings, SVM |
| Voice recognition | Resemblyzer, voice embeddings |
| Image processing | PIL, NumPy |

## Typical Workflow

1. A teacher signs in and creates a subject.
2. The teacher enrolls students and shares the subject code.
3. Students join the subject and access their student dashboard.
4. The teacher selects a subject and uploads classroom photos for face analysis, or uses the voice attendance workflow.
5. Attendance records are available from the teacher dashboard, while students can view their attendance information.

## Run Locally

Clone the main application repository:

```bash
git clone https://github.com/Himanshu-verma121/snapclass-main.git
cd snapclass-main
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Configure the Supabase credentials and settings required by the application, then start Streamlit:

```bash
streamlit run app.py
```

The face and voice dependencies may require additional system packages or model assets depending on the operating system.

## Privacy and Accuracy

- Face and voice data are biometric information. Obtain informed consent before enrollment or attendance processing, and restrict access to stored data.
- Recognition systems can produce false matches or fail to recognize a person. Attendance results should have a teacher review process.
- Matching thresholds and recognition accuracy should be evaluated under representative classroom conditions.
- Keep Supabase credentials private. Do not commit secret keys to the repository.

## Known Limitations

- The reviewed voice speaker-identification implementation contains a return inside the candidate loop, which may prevent checking every enrolled candidate.
- Face matching uses a fixed distance threshold and a special single-student path. These behaviors should be evaluated with tests and real-world data.
- Recognition accuracy should not be assumed without systematic evaluation.
