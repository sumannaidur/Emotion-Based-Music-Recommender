# Security and local configuration

This is a student project, not a production-ready service. Never publish API keys, session cookies, user databases, or passwords. Copy .env.example to .env locally and populate your own credentials.

- app.py uses MySQL and needs DB_HOST, DB_USER, DB_PASSWORD and DB_NAME; configure a dedicated non-root account and initialize its schema before running.
- full1.py uses SQLite. Run python setup_db.py to create an empty local music_project.db before running it. Back up your own local data before changing databases.
- Both Flask versions require FLASK_SECRET_KEY (generate a new random value, e.g. python -c "import secrets; print(secrets.token_hex(32))"), SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET and GEMINI_API_KEY.
- Older scripts under old/ use Spotify credentials and, where applicable, YOUTUBE_API_KEY. main_v2.py uses numbered Spotify credential pairs (see .env.example).
- Debug mode is disabled by default; never expose this development server publicly.
- The cache, cookies and database were removed from the current branch. These files and prior literal credentials may still exist in historical commits. Treat them as compromised: revoke and rotate exposed credentials with the provider, invalidate affected sessions, and coordinate Git history remediation with all collaborators. Do not put replacements in commits.

No live API or authentication testing is implied by this remediation.
