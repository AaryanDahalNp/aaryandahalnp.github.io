"""Facts about me and the site. Edit this file for anything that is not a project or an article."""

SITE_URL = "https://aaryandahalnp.github.io"  # no trailing slash; used for the sitemap and canonical links

PROFILE = {
    "name": "Aaryan Dahal",
    "email": "aaryandahal2064@gmail.com",
    "github": "https://github.com/AaryanDahalNp",
    "linkedin": "https://www.linkedin.com/in/aaryan-dahal-816867278",
    "site_repo": "https://github.com/AaryanDahalNp/aaryandahalnp.github.io",
    "resume": "/static/documents/Aaryan-Dahal-Resume.pdf",
    "intro": [
        "Hi, I'm Aaryan. I'm from Bhaktapur, Nepal, and I'm a first-year computer science student "
        "at Howard University in Washington, D.C.",
        "Lately I've been testing how well activity recognition models work on people they haven't "
        "seen, and building an in-memory database in C++. Below are four projects, each with its code "
        "and the measurements I made.",
    ],
    "about": [
        "I'm originally from Bhaktapur, Nepal, and I came to Howard on a Full Presidential "
        "Scholarship. I'm in my first year, and most of the work on this site is from the past six months.",
        "What I like most is changing one condition and seeing what breaks: a person the model hasn't "
        "seen, a different phone, a save that runs in a child process. I'm interested in machine "
        "learning and systems programming, and I'd like to keep working on both through internships "
        "and undergraduate research.",
    ],
    # The Kaggle notebook. Facts were read from the public notebook page in December 2026;
    # the year comes from the original brief (the page only says "a year ago").
    # It is a medal for the notebook, not a competition placement.
    "kaggle": {
        "url": "https://www.kaggle.com/code/aaryandahalnp/predict-fertilizer-xgboost",
        "title": "Predict Fertilizer XGBoost",
        "year": "2025",
        "medal": "Bronze",
        "competition": "Predicting Optimal Fertilizers",
        "facts": [
            ("Model", "XGBoost, in Python"),
            ("Competition", "Predicting Optimal Fertilizers"),
            ("Private score", "0.33860"),
            ("Run time", "2 min 22 s, final version (5 of 5)"),
            ("Reception", "10 votes, 2 copies, Apache 2.0 licence"),
        ],
    },
}
