# CineSageAI

Extracts structured, Pydantic-validated JSON movie information from a plain-text movie description using LangChain and Groq (`openai/gpt-oss-20b`).

## Files

- [`core.py`](./core.py) — `MovieInfo` Pydantic schema, `PydanticOutputParser` chain, and CLI entry point.
- [`app.py`](./app.py) — Streamlit UI with one-click sample descriptions, error handling, and JSON output.

## Extracted Fields

`movie_name`, `director`, `release_year`, `cast`, `genre`, `plot`, `imdb_rating`, `key_highlights`

## Setup & Run

Ensure `GROQ_API_KEY` is set in the root `.env` file and the virtual environment is active.

**Streamlit UI:**
```powershell
streamlit run 02CineSageAI/app.py
```

**CLI:**
```powershell
python 02CineSageAI/core.py
```
