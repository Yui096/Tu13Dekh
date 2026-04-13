# 🎬 Tu13Dekh

A Django-based movie tracker with AI-powered recommendations based on your mood and personal watchlist.

## 🚀 Features

* 🔐 User authentication (login/signup/logout)
* 🔎 Search movies via TMDB API
* ➕ Add movies to **Watchlist** or **Watched**
* 🔁 Move movies between lists
* 🤖 AI recommendations based on mood + your watchlist
* 🖼️ Clean UI with posters

## 🛠️ Tech Stack

* **Backend:** Django (Python)
* **Frontend:** HTML, CSS, Bootstrap
* **APIs:** TMDB API, Groq (LLM)
* **Database:** SQLite

## ⚙️ Setup Instructions

1. Clone the repo:

   ```bash
   git clone https://github.com/YOUR_USERNAME/Tu13Dekh.git
   cd Tu13Dekh
   ```

2. Create virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create `.env` file:

   ```
   TMDB_API_KEY=your_tmdb_key
   GROQ_API_KEY=your_groq_key
   ```

5. Run server:

   ```bash
   python manage.py runserver
   ```

## 🤖 How AI Works

* Takes **user mood** input
* Checks **user watchlist**
* Suggests movies:

  * From watchlist (if relevant)
  * Otherwise from global popular movies


## 👨‍💻 Author

Ritesh Thorat
