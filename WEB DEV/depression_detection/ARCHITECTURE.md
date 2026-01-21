# MindCare Application Architecture

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER BROWSER (Frontend)                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              index.html (Web Interface)              │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Navigation Bar (Logo, Menu, Links)           │  │  │
│  │  ├────────────────────────────────────────────────┤  │  │
│  │  │  Hero Section (Welcome, Call to Action)       │  │  │
│  │  ├────────────────────────────────────────────────┤  │  │
│  │  │  Stats Section (Training Data, Metrics)       │  │  │
│  │  ├────────────────────────────────────────────────┤  │  │
│  │  │  MAIN: Depression Detection Analyzer          │  │  │
│  │  │  ┌──────────────┐       ┌──────────────┐      │  │  │
│  │  │  │  Input Area  │       │ Results Area │      │  │  │
│  │  │  │              │       │              │      │  │  │
│  │  │  │ Textarea     │──────▶│ Risk Gauge   │      │  │  │
│  │  │  │              │  API  │ Advice       │      │  │  │
│  │  │  │ [Analyze]    │       │ Resources    │      │  │  │
│  │  │  └──────────────┘       └──────────────┘      │  │  │
│  │  ├────────────────────────────────────────────────┤  │  │
│  │  │  Resources Section (Help Links, Support)      │  │  │
│  │  ├────────────────────────────────────────────────┤  │  │
│  │  │  About Section (How It Works, Process)        │  │  │
│  │  ├────────────────────────────────────────────────┤  │  │
│  │  │  Contact & Footer (Support Information)       │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  style.css (Styling)        script.js (Interactivity)      │
└─────────────────────────────────────────────────────────────┘
                              △
                              │ HTTPS/AJAX
                              │
         ┌────────────────────┴────────────────────┐
         │                                         │
         │    Flask Web Server (Backend)           │
         │    flask_app.py                         │
         │                                         │
         │  ┌─────────────────────────────────┐  │
         │  │  Routes:                        │  │
         │  │  • GET  / (serve index.html)    │  │
         │  │  • POST /api/detect (analyze)   │  │
         │  │  • GET  /api/stats (metrics)    │  │
         │  └─────────────────────────────────┘  │
         │                                         │
         │  ┌─────────────────────────────────┐  │
         │  │  Text Processing Pipeline:      │  │
         │  │  1. Receive text input          │  │
         │  │  2. Validate text length        │  │
         │  │  3. Vectorize with TF-IDF       │  │
         │  │  4. Predict with ML Model       │  │
         │  │  5. Generate probability        │  │
         │  │  6. Find similar samples        │  │
         │  │  7. Return advice               │  │
         │  └─────────────────────────────────┘  │
         │                                         │
         │  ┌─────────────────────────────────┐  │
         │  │  Data Processing:               │  │
         │  │  • Calculate statistics         │  │
         │  │  • Similarity matching          │  │
         │  │  • Error handling               │  │
         │  └─────────────────────────────────┘  │
         │                                         │
         └────────────────────────────────────────┘
                              △
                              │
                 ┌────────────┼────────────┐
                 │            │            │
                 ▼            ▼            ▼
            ┌──────────┐ ┌──────────┐ ┌──────────┐
            │ ML Model │ │TF-IDF    │ │ Dataset  │
            │          │ │Vectorizer│ │ CSV      │
            │model.pkl │ │tfidf.pkl │ │Files     │
            │          │ │          │ │          │
            │Logistic  │ │Trained   │ │Training  │
            │Regression│ │on text   │ │Data      │
            │          │ │features  │ │          │
            └──────────┘ └──────────┘ └──────────┘


```

## Data Flow Diagram

```
User Input (Text)
       │
       ▼
┌──────────────────┐
│  Validation      │ ← Check length, empty, etc
└──────────────────┘
       │
       ▼
┌──────────────────┐
│  TF-IDF          │ ← Vectorize text to numbers
│  Vectorization   │
└──────────────────┘
       │
       ▼
┌──────────────────┐
│  ML Model        │ ← Predict class (0 or 1)
│  Prediction      │
└──────────────────┘
       │
       ▼
┌──────────────────┐
│  Probability     │ ← Get confidence score
│  Extraction      │
└──────────────────┘
       │
       ▼
┌──────────────────┐
│  Advice          │ ← Find similar text
│  Generation      │   in dataset
└──────────────────┘
       │
       ▼
┌──────────────────┐
│  Format Results  │ ← Create JSON response
└──────────────────┘
       │
       ▼
┌──────────────────┐
│  Display Output  │ ← Show gauge, advice,
│  in Browser      │   resources


```

## Technology Stack

```
┌─────────────────────────────────────────┐
│         FRONTEND TECHNOLOGIES            │
├─────────────────────────────────────────┤
│  • HTML5       → Structure & Markup      │
│  • CSS3        → Styling & Animations   │
│  • JavaScript  → Interactivity & Logic  │
│  • Font Awesome→ Icons                  │
└─────────────────────────────────────────┘
           △
           │
         HTTP
           │
           ▼
┌─────────────────────────────────────────┐
│      WEB FRAMEWORK & SERVER              │
├─────────────────────────────────────────┤
│  • Flask       → Web framework          │
│  • Python 3    → Backend language       │
│  • Werkzeug    → WSGI toolkit           │
│  • JSON        → Data format            │
└─────────────────────────────────────────┘
           △
           │
      Python API
           │
           ▼
┌─────────────────────────────────────────┐
│    MACHINE LEARNING & DATA LIBRARIES     │
├─────────────────────────────────────────┤
│  • scikit-learn → ML algorithms         │
│  • pandas      → Data manipulation      │
│  • numpy       → Numerical computing    │
│  • pickle      → Model serialization    │
└─────────────────────────────────────────┘
           △
           │
      Data Access
           │
           ▼
┌─────────────────────────────────────────┐
│         DATA LAYER                       │
├─────────────────────────────────────────┤
│  • model.pkl                → Saved ML  │
│  • tfidf.pkl                → Vectorizer│
│  • CSV Files                → Datasets  │
│  • Local Filesystem         → Storage   │
└─────────────────────────────────────────┘

```

## Request-Response Cycle

```
BROWSER                          FLASK SERVER

User Input
   │
   └──────────────────────────────────▶│ Receive POST /api/detect
                                       │
                                       ├─ Parse JSON
                                       ├─ Validate text
                                       ├─ Vectorize (TF-IDF)
                                       ├─ Predict (Model)
                                       ├─ Get probability
                                       ├─ Generate advice
                                       ├─ Format response
                                       │
   Display Results               Send JSON
   │ ◀─────────────────────────────────┘
   │
   ├─ Update gauge chart
   ├─ Display prediction
   ├─ Show advice
   └─ Highlight resources

```

## Component Interactions

```
┌─────────────────────────────────────────────────┐
│        USER INTERACTION FLOW                     │
└─────────────────────────────────────────────────┘

1. NAVIGATION
   └─▶ Smooth scroll to sections
   └─▶ Load full page content

2. TEXT INPUT
   └─▶ Real-time character count
   └─▶ Validation on input

3. ANALYSIS
   └─▶ Show loading spinner
   └─▶ Disable buttons
   └─▶ Send AJAX request

4. RESULTS
   └─▶ Animate gauge chart
   └─▶ Color code by risk level
   └─▶ Display advice
   └─▶ Show disclaimer

5. RESOURCES
   └─▶ Help links
   └─▶ Crisis hotlines
   └─▶ Professional services

6. MOBILE
   └─▶ Responsive layout
   └─▶ Touch-friendly buttons
   └─▶ Optimized viewport

```

## Model Pipeline

```
Raw Text Input
    │
    ▼
┌─────────────────────┐
│ Text Preprocessing  │
│ • Lowercase         │
│ • Remove special    │
│ • Tokenization      │
└─────────────────────┘
    │
    ▼
┌─────────────────────┐
│ Feature Extraction  │
│ TF-IDF Vectorizer   │
│ • 8000 features     │
│ • 1-2 grams         │
│ • Min freq = 1      │
└─────────────────────┘
    │
    ▼
┌─────────────────────┐
│ Logistic Regression │
│ • Binary class      │
│ • Class weighted    │
│ • 2000 iterations   │
└─────────────────────┘
    │
    ▼
┌─────────────────────┐
│ Prediction Output   │
│ • Class label       │
│ • Probability (0-1) │
│ • Confidence score  │
└─────────────────────┘
    │
    ▼
Similarity Matching
│
└─▶ Find similar text in dataset
└─▶ Extract advice column
└─▶ Return recommendation

```

## File Dependencies

```
flask_app.py (Main Server)
    │
    ├─▶ model.pkl (Required for predictions)
    │
    ├─▶ tfidf.pkl (Required for vectorization)
    │
    ├─▶ depression_dataset_large.csv (Required for advice)
    │
    └─▶ templates/index.html (Required to serve)
            │
            └─▶ static/style.css (Required for styling)
            │
            └─▶ static/script.js (Required for interactivity)

```

## Error Handling Flow

```
User Input
    │
    ├─ Empty? ──▶ Show error message
    │
    ├─ Too short? ──▶ Show warning
    │
    ├─ Too long? ──▶ Truncate to 5000 chars
    │
    └─ Valid? ──▶ Send to server
                   │
                   ├─ Model load error? ──▶ Error response
                   │
                   ├─ Data error? ──▶ Error response
                   │
                   └─ Success ──▶ Return results
                                  │
                                  └─ Display in UI

```

## Performance Optimization

```
Browser Performance:
├─ CSS Grid/Flexbox (fast layout)
├─ Hardware acceleration (animations)
├─ Minimal DOM manipulation
├─ Debounced event listeners
├─ Lazy loading resources

Server Performance:
├─ Cached model loading (@cache_resource)
├─ Efficient pandas operations
├─ Vectorized predictions
├─ JSON serialization
├─ Minimal I/O operations

Data Performance:
├─ Pre-trained models (no retraining)
├─ Indexed datasets (fast lookup)
├─ Efficient TF-IDF vectors
├─ Cosine similarity (fast matching)

```

---

This architecture ensures:
✓ Clean separation of concerns
✓ Fast response times
✓ Scalable design
✓ Easy maintenance
✓ Good error handling
✓ Professional UX
