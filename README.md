# 🚀 Self-Hosted Media Server (FastAPI)

A lightweight, high-performance, and independent Media Server built with **FastAPI (Python)** designed to handle file storage (images & videos) for educational platforms. This service operates decoupled from the main Node.js backend to optimize bandwidth and system performance.

---

## 🎯 Features
- **Decoupled Architecture:** Separates heavy media handling from core business logic (Node.js API).
- **Fast Image Upload:** Validates file extensions (`.png`, `.jpg`, `.jpeg`, `.webp`) and securely stores them with unique timestamps.
- **Static File Serving:** Instantly serves stored images via static public URLs.
- **CORS Enabled:** Pre-configured for cross-origin resource sharing with frontend frameworks (React, Next.js).
- **Future-Ready for AI:** Built on top of FastAPI to seamlessly integrate Machine Learning / AI processing models (e.g., video processing, computer vision) in upcoming updates.

---

## 🛠️ Tech Stack & Concepts
- **Framework:** FastAPI (Python) - Utilizing ASGI for asynchronous concurrency.
- **Storage Strategy:** **Self-hosted Local Storage** (File-system based). Dumps binary data directly into local disks to bypass expensive 3rd-party cloud providers.
- **Server:** Uvicorn (Lightning-fast ASGI server).

> ⚠️ **Note on Scalability:** Since this project utilizes local server disk storage, storage space is bound to the host machine's physical hardware capacity. Monitor disk I/O and available space to prevent server failure due to out-of-storage exceptions.

---
