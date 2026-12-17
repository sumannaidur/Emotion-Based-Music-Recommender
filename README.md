# Emotion-Based Music Recommender

A final-year Information Science and Engineering team project exploring personalized music recommendations based on emotion. The repository includes Flask prototypes for text, voice and face input, Spotify integration, Gemini-based mood analysis, and separate music data and audio analysis scripts.

## Demo

![Historical project demo](media/demo.gif)

The demo is historical evidence, not a guarantee that the current external services still work.

## Project structure

| File | Purpose |
| --- | --- |
| app.py | Flask prototype using MySQL |
| full1.py | Flask prototype using SQLite |
| setup_db.py | Initialize empty local SQLite tables |
| main_v2.py | Separate music data and analysis pipeline |
| templates/ and static/ | User interface resources |
| old/ | Historical experiments |
| tests/ | Offline source and database checks |

## Local setup

Python 3.11 is the baseline for the offline checks. The application dependencies, external service availability and model compatibility have not been fully qualified.

    git clone https://github.com/sumannaidur/Emotion-Based-Music-Recommender.git
    cd Emotion-Based-Music-Recommender
    python -m venv .venv

Activate the environment, then:

    python -m pip install -r requirements.txt

Copy .env.example to .env locally and configure your own newly issued credentials. The SQLite prototype uses FLASK_SECRET_KEY, SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET and GEMINI_API_KEY. See SECURITY.md. Do not commit populated environment files.

Initialize and start the SQLite prototype:

    python setup_db.py
    python full1.py

Open http://localhost:5000. The MySQL variant additionally requires a configured database and schema. The separate main_v2.py pipeline uses numbered Spotify credential pairs. External APIs, downloads, model dependencies and end-to-end application functionality are not covered by the offline checks.

## Test evidence

    python -m unittest discover -s tests -v

These checks require only Python's standard library. They validate source compilation, dynamic Flask route declarations and SQLite schema creation with synthetic records in a temporary database. They do not establish that authentication, recommendation accuracy or external integrations work.

[Offline portfolio checks workflow](https://github.com/sumannaidur/Emotion-Based-Music-Recommender/actions/workflows/offline-checks.yml)

## Security

Secrets and generated authentication/database artifacts were removed from the current branch. Historical commits may still contain sensitive material. Exposed credentials must be revoked or rotated before using the application; see SECURITY.md. This is a student prototype, not a production service.

## Team

Suman Naidu R, Yashaswini N P, Divya L

B.E. Information Science, APS College of Engineering (2021–2025).

## Technologies

Python, Flask, SQLite, MySQL, Spotify, Google Gemini, DeepFace, Librosa, HTML, CSS and JavaScript.
