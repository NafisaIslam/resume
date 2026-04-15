# Nafisa Islam — Resume

My up-to-date CV in English and German, along with the Python generator that produces both formats (DOCX + PDF) from a single content file.

## Download

| | English | German |
|---|---|---|
| **PDF** | [`Resume_NafisaIslam2026_EN.pdf`](./Resume_NafisaIslam2026_EN.pdf) | [`Resume_NafisaIslam2026_DE.pdf`](./Resume_NafisaIslam2026_DE.pdf) |
| **DOCX** | [`Resume_NafisaIslam2026_EN.docx`](./Resume_NafisaIslam2026_EN.docx) | [`Resume_NafisaIslam2026_DE.docx`](./Resume_NafisaIslam2026_DE.docx) |

## About me

Junior **Python Developer** (FastAPI · Django · React) based in Chemnitz, Germany. M.Sc. Web Engineering, TU Chemnitz (2019 – 2025). Open to backend, full-stack, and AI/ML growth paths. Unrestricted work authorization in Germany — immediately available.

- [LinkedIn](https://www.linkedin.com/in/nafisaislamtuc/)
- [Xing](https://www.xing.com/profile/Nafisa_Islam3/cv)
- [GitHub](https://github.com/NafisaIslam)

## Portfolio projects

- **[jobtracker](https://github.com/NafisaIslam/jobtracker)** — Job-application tracker REST API · FastAPI · SQLAlchemy async · PostgreSQL · Docker · GitHub Actions · 29 pytest integration tests
- **[whiskers](https://github.com/NafisaIslam/whiskers)** — Cat-food e-commerce API with personalised product recommendations (life-stage + allergy aware) · Django 5 + DRF · PostgreSQL · JWT · 26 pytest-django tests

## Regenerate the resume files

Both PDFs and both DOCX files are generated from a single Python script using `python-docx` and `reportlab`, with the Inter font embedded from `resume_assets/`.

```bash
pip install python-docx reportlab
python build_resume.py
```

Edit the `EN` / `DE` `ResumeContent` objects near the top of `build_resume.py`, then re-run. Both language variants share the same layout code.

## Design

Traditional German **tabellarischer Lebenslauf** (single-column) layout:

- Thin blue accent bar at the top of each page
- Name + contact on the left, photo on the right
- Blue section headings (`#0B5394`)
- Company bold · role italic navy · dates grey · bullets below
- Inter typeface embedded in the PDF (falls back to Calibri in Word if not installed locally)

## License

Content © Nafisa Islam. The generator script (`build_resume.py`) is MIT-licensed — feel free to adapt it for your own CV.
