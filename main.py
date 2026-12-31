"""Deployment Troubleshooting Test App — Render Build/Dependency Error Experiment.

Author: Nirudi Sai Karthikeya
Email: nirudisaikarthikeya@gmail.com
"""

from fastapi import FastAPI

app = FastAPI(title="Render Troubleshooting Test API — Nirudi Sai Karthikeya")


@app.get("/")
def health():
    return {
        "status": "ok",
        "message": "Render troubleshooting test service is healthy!",
        "author": "Nirudi Sai Karthikeya",
    }
