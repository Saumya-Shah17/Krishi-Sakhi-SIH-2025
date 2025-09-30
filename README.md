## Krishi Sakhi

AI-powered agritech assistant that helps farmers detect crop diseases, get localized advisory through a chatbot, analyze soil health, browse agri products, and stay updated with agri news — optimized for six crops: sugarcane, jowar, apple, coconut, grapes, and tomato.

### Key Features
- **Crop Disease Detection (YOLOv8)**: Upload an image to detect crop diseases using trained models per crop.
- **RAG Chatbot (Groq Llama 3.1)**: Domain-restricted assistant answering queries for six crops only, grounded on curated PDFs.
- **Soil Health Analyzer**: Input soil parameters and get detailed analysis, charts, and a structured report.
- **Agri Marketplace Search**: Search for agriculture-related products only; filters out unrelated queries.
- **News & Video Insights**: Extracts relevant agri news and YouTube insights.
- **Multilingual-ready UI**: Clean Flask UI with pages per crop and finance/marketplace/news sections.

### Tech Stack
- **Backend**: Flask (Python)
- **AI/ML**: Ultralytics YOLOv8, LangChain, Groq `llama-3.1-8b-instant`, Chroma vector store
- **Data Processing/Plots**: pandas, matplotlib
- **Other**: python-dotenv, requests, OpenCV

### Project Structure
```text
Krishi Sakhi/
  app.py                 # Flask app, routes, YOLO inference, pages
  bot.py                 # RAG chain (LangChain + Groq + Chroma) scoped to six crops
  soil.py                # Soil analysis logic, plotting, report generation
  product.py             # Marketplace search utilities with domain validation
  News1.py               # News/YouTube processing helpers
  model/                 # YOLO models (.pt) for each crop
  data/                  # Knowledge base PDFs for chatbot
  All resources/         # Reference PDFs grouped by crop
  templates/             # Jinja2 HTML templates (home, crops, chatbot, news, etc.)
  static/                # CSS, images
  uploads/               # Uploaded images for disease detection
  requirements.txt       # Python dependencies
```

### Setup
1) Create and activate a virtual environment
```bash
python3 -m venv .venv && source .venv/bin/activate
```

2) Install dependencies
```bash
pip install -r requirements.txt
```

3) Environment variables
Create a `.env` file in the project root:
```bash
FLASK_SECRET_KEY=change-me
GROQ_API_KEY=your_groq_api_key
```

4) Run the app
```bash
export FLASK_APP=app.py
flask run --host=0.0.0.0 --port=5000
# or
python app.py
```

### Core Workflows
- **Disease Detection**
  - Go to a crop page (e.g., `Tomato`, `Grape`, etc.) and upload an image.
  - The model in `model/*.pt` is used to detect disease classes; results rendered in the page.

- **Chatbot (RAG)**
  - Open `chatbot` page and ask questions only about sugarcane, jowar, apple, coconut, grapes, and tomato.
  - Uses PDFs in `data/` to ground answers; declines unrelated topics.

- **Soil Analysis**
  - Enter soil parameters; receive numeric analysis, charts, and a recommendation table.
  - Charts are generated server-side using matplotlib (headless backend).

- **Marketplace**
  - Search for products. Non-agri queries are rejected; valid ones fetch curated results.

- **News/YouTube**
  - Extract relevant video IDs and parse responses for agri-focused updates.

### Models
- Place the trained YOLO weights in `model/`:
  - `Apple.pt`, `coconut.pt`, `Grape.pt`, `jowar.pt`, `Tomato.pt`
  - Also includes `Step-1-yolov8.pt`, `Step-2-yolov8.pt` if your pipeline needs multi-stage detection.

### API Keys
- Sign up at Groq and create an API key for `llama-3.1-8b-instant`.
- Put the key in `.env` as `GROQ_API_KEY`.

### Screenshots
Add screenshots/GIFs to `static/images/` and embed them here.

### Troubleshooting
- If plots fail on servers without display, confirm `matplotlib` backend is set to `Agg` (handled in `app.py`).
- If chatbot returns empty or off-topic answers, verify PDFs under `data/` exist and `GROQ_API_KEY` is set.
- If uploads fail, ensure `uploads/` directory exists and file extensions are allowed.

### Contributing
Pull requests are welcome. For major changes, please open an issue to discuss what you would like to change.

### License
Add your preferred license, e.g., MIT. Include a `LICENSE` file.


