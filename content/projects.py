"""The four projects and the one article. To add a project, add a dictionary here and a template
in templates/projects/ (see README, "Adding a new project")."""

PROJECTS = [
    {
        "slug": "activity-recognition",
        "theme": "har",  # picks the colour set in static/css/style.css
        "template": "projects/activity_recognition.html",
        "weight": "lead",  # "lead" projects get a larger heading on the homepage
        "title": "Human activity recognition on people and phones the model hasn't seen",
        "short_title": "Human Activity Recognition",
        "dates": "Oct 2026 – Dec 2026",
        "tech": "Python, PyTorch, scikit-learn",
        "repo": "https://github.com/AaryanDahalNp/activity-recognition-model",
        "problem": (
            "Phone-sensor activity recognition is usually scored on randomly split data, so windows "
            "from the same person end up in both training and testing. I wanted to measure how much "
            "that flatters the result, and what happens on a new phone."
        ),
        "contribution": (
            "I designed and ran the whole study: the evaluation splits, a small 1D CNN with two "
            "logistic regression baselines, rotation augmentation, and confidence intervals "
            "resampled over people."
        ),
        "highlight": (
            "Holding out one person at a time, the CNN averages 0.93 macro-F1, but one participant "
            "scores 0.65 and five score 1.00. Random splitting adds 3.9 points (95% CI 2.0 to 6.4)."
        ),
        "description": (
            "A small experimental study of how well a smartphone activity recognition model "
            "generalizes to new people and new phones, with leave-one-subject-out evaluation."
        ),
    },
    {
        "slug": "redis-lite",
        "theme": "redis",  # picks the colour set in static/css/style.css
        "template": "projects/redis_lite.html",
        "weight": "lead",
        "title": "redis-lite, a Redis-compatible in-memory database in C++20",
        "short_title": "Redis-Lite",
        "dates": "Jul 2026 – Oct 2026",
        "tech": "C++20, TCP, kqueue",
        "repo": "https://github.com/AaryanDahalNp/redis-lite",
        "problem": (
            "I wanted to understand what sits behind a simple SET and GET: how a server reads "
            "half-arrived requests off a socket, keeps data in memory, and survives a crash."
        ),
        "contribution": (
            "I wrote it from scratch: the protocol parser, a single-threaded kqueue event loop, "
            "63 commands, key expiry, two kinds of persistence, replication, and the tests and "
            "benchmark tools."
        ),
        "highlight": (
            "Saving one million keys with SAVE blocks the server for 286 ms. Doing the save in a "
            "forked child cuts the stall to 6 ms, because the main process only pays for the fork."
        ),
        "description": (
            "A Redis-compatible in-memory database written from scratch in C++20: event loop, "
            "persistence, replication, tests and benchmarks, with the trade-offs spelled out."
        ),
    },
    {
        "slug": "syllabus-planner",
        "theme": "syllabus",  # picks the colour set in static/css/style.css
        "template": "projects/syllabus_planner.html",
        "weight": "regular",
        "title": "Syllabus Planner, a local app for checking syllabus dates before they reach your calendar",
        "short_title": "Syllabus Planner",
        "dates": "2026",
        "tech": "Python, Django, SQLite, Gemini API, Google Calendar API",
        "repo": "https://github.com/AaryanDahalNp/syllabus-planner",
        "problem": (
            "Dates in a syllabus are buried in prose, and an AI model can misread them. I wanted a "
            "tool where nothing reaches Google Calendar until I've checked it against the source text."
        ),
        "contribution": (
            "I built the Django app: text and PDF ingestion, Gemini extraction behind explicit "
            "consent, the review screen, and the calendar preview and sync logic."
        ),
        "highlight": (
            "Each suggested event keeps the excerpt it came from, and a calendar write is refused "
            "if the calendar changed after the preview was made."
        ),
        "status": "A prototype. 27 automated tests pass; I haven't yet verified a live Gemini extraction or a real calendar write.",
        "description": (
            "A local-first Django prototype that turns syllabus text into reviewable event drafts "
            "and previews every Google Calendar change before anything is written."
        ),
    },
    {
        "slug": "agricultural-credit-scoring",
        "theme": "credit",  # picks the colour set in static/css/style.css
        "template": "projects/agricultural_credit.html",
        "weight": "regular",
        "title": "Agricultural credit scoring prototype",
        "short_title": "Agricultural Credit Scoring",
        "dates": "Jun 2026 – present",
        "tech": "Python, Sentinel-2, XGBoost",
        "repo": None,  # no public repository, so no link is shown
        "problem": (
            "Farmers without bank records are hard for a lender to assess. Our hackathon idea was "
            "to use satellite vegetation data as one signal."
        ),
        "contribution": (
            "I built this with one teammate. I proposed the idea, cleaned the Sentinel-2 vegetation "
            "series and filled gaps in it, and implemented the XGBoost model and the rule-based score."
        ),
        "highlight": (
            "The model is trained on 500 synthetic examples, so the prototype says nothing about real "
            "repayment. The idea won Best Idea at the Embark Startup Innovation Hackathon."
        ),
        "description": (
            "A hackathon prototype for scoring farmers without banking records from satellite "
            "vegetation data, written up with its limits: the training data is synthetic."
        ),
    },
]

WRITING = [
    {
        "slug": "why-not-talk-tomorrow",
        "theme": "essay",
        "template": "writing/why_not_talk_tomorrow.html",
        "title": "Why Not Talk Tomorrow?",
        "category": "Research essay",
        "course": "ENGW 102, Howard University",
        "date": "November 16, 2026",
        "date_iso": "2026-11-16",
        "preview": (
            "The group chat with my grade 10 friends went quiet, and nobody had a fight to blame. "
            "I wanted to understand why a message that takes seconds to send came to feel like "
            "something I had to work up to, and what research on old friendships says about it."
        ),
        "presentation": "https://aaryandahalnp.github.io/why-not-talk-tomorrow/",
        "presentation_repo": "https://github.com/AaryanDahalNp/why-not-talk-tomorrow",
        "pdf": "/static/documents/Why-Not-Talk-Tomorrow-Aaryan-Dahal.pdf",
        "description": (
            "A research essay on why friendships fade after a long silence and why the first message "
            "is harder to send, and better received, than we expect."
        ),
    },
]

PROJECTS_BY_SLUG = {p["slug"]: p for p in PROJECTS}
WRITING_BY_SLUG = {w["slug"]: w for w in WRITING}

CERTIFICATE = {
    "pdf": "/static/documents/Embark-Best-Idea-Certificate.pdf",
    "image": "/static/images/embark-certificate.webp",
    "width": 1551,
    "height": 1106,
    "alt": (
        "Certificate of Achievement presented to Aaryan Dahal for achieving Best Idea in the Embark "
        "Startup Innovation Hackathon, organized by Embark Business Incubation Center at Embark "
        "College, held on 28 and 29 June 2026. Signed by Saurav Satyal, Academic/Incubation Lead, "
        "Embark College, and Kabita Khadka Malla, Incubation Manager, Embark Business Incubation Center."
    ),
}
