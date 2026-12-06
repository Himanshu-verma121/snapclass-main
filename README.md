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

## Demo & Screenshots

The live application is available above. Screenshots can be added to `docs/images/` using the filenames below.

| Screen | Screenshot file |
|---|---|
| Role Selection | `docs/images/role-selection.png` |
| Teacher Dashboard | `docs/images/teacher-dashboard.png` |
| Student Dashboard | `docs/images/student-dashboard.png` |
| Face Attendance | `docs/images/face-attendance.png` |
| Voice Attendance | `docs/images/voice-attendance.png` |
| Attendance Reports | `docs/images/attendance-reports.png` |

> **Screenshot setup:** Create the `docs/images/` folder if it does not exist, add the screenshots using these exact filenames, and then embed them here with Markdown image links. No screenshot image files are currently present in this repository's tracked image assets for this demo section.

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
