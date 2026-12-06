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

## Screenshots

<img width="1906" height="982" alt="Screenshot 2026-08-12 170944" src="https://github.com/user-attachments/assets/1d0fe0eb-da89-41dc-ba46-83bfa198ca24" />
<img width="1133" height="673" alt="bio-metric-stud" src="https://github.com/user-attachments/assets/6773040b-b729-4d4f-b782-b6b28f9a51c9" />
<img width="1899" height="989" alt="Screenshot 2026-08-12 171045" src="https://github.com/user-attachments/assets/91e8ca71-a672-4b62-b3a4-39fefe28e893" />
<img width="1527" height="919" alt="Screenshot 2026-08-12 171244" src="https://github.com/user-attachments/assets/e165d47c-04f7-4f08-a0b4-7bcc4fe6f39f" />
<img width="1224" height="876" alt="Screenshot 2026-08-12 171309" src="https://github.com/user-attachments/assets/842dba64-4e63-4515-bfa0-a1e108ded8cf" />
<img width="1562" height="876" alt="Screenshot 2026-08-12 171428" src="https://github.com/user-attachments/assets/b4418ebb-f9ab-4cd5-a8e5-0a2522341fd2" />
<img width="1435" height="838" alt="Screenshot 2026-08-12 171410" src="https://github.com/user-attachments/assets/3abad790-af7d-49f4-bb65-6a2482c208d9" />
<img width="1595" height="823" alt="Screenshot 2026-08-12 171519" src="https://github.com/user-attachments/assets/6ff0bcb2-e558-458d-910f-b027afc16d51" />
<img width="1567" height="903" alt="Screenshot 2026-08-12 171619" src="https://github.com/user-attachments/assets/2e09743b-7f7b-45dc-822d-61715aba91aa" />
<img width="1627" height="909" alt="Screenshot 2026-08-12 171644" src="https://github.com/user-attachments/assets/efc3a5cc-4b5c-4c13-980b-d25de192d690" />
<img width="1378" height="890" alt="Screenshot 2026-08-12 172735" src="https://github.com/user-attachments/assets/7e0d0eed-edc3-4486-b6e6-225ee28ac9d4" />
<img width="1459" height="901" alt="Screenshot 2026-08-12 172831" src="https://github.com/user-attachments/assets/1a6c4430-af5c-4302-b504-7cc410a42e25" />
<img width="1374" height="770" alt="Screenshot 2026-08-12 172931" src="https://github.com/user-attachments/assets/f4aeeff9-59af-441c-84ff-ea31e6d6513f" />
<img width="1482" height="786" alt="Screenshot 2026-08-12 172948" src="https://github.com/user-attachments/assets/7dc2e3c0-644b-4d54-8994-61615a56bfb9" />
<img width="1554" height="780" alt="Screenshot 2026-08-12 173001" src="https://github.com/user-attachments/assets/67ea5362-ec98-444a-ba9b-d76c66898abf" />
<img width="1471" height="900" alt="Screenshot 2026-08-12 173038" src="https://github.com/user-attachments/assets/74fb53de-6df5-455b-ab5d-1bbe032a560d" />
