# Small Data. Big Voice.

### AI for the Linguistic Frontier

**Every language deserves an intelligent voice.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Grok](https://img.shields.io/badge/Grok-xAI-black)
![License](https://img.shields.io/badge/License-Apache_2.0-blue)
![Human-in-the-Loop](https://img.shields.io/badge/AI-Human--in--the--Loop-teal)

## Mission

Bridging language barriers in artificial intelligence through human-guided training, natural speech and linguistic representation for low-resource and underrepresented languages.

## Overview

**Small Data. Big Voice.** is an open-source, human-in-the-loop AI training and evaluation workbench designed to improve multilingual voice and language capabilities through structured linguistic feedback, speech annotation, translation, localization and high-quality training data generation.

The platform combines foundation model integration, digital signal processing and human linguistic expertise to investigate AI performance across the linguistic long tail.


## Application Preview

### Interactive Voice & Audio Annotation Studio

![Voice and Audio Annotation Studio](images/voice_audio_annotation_studio.png)

*Illustrative interface preview showcasing interactive waveform
selection, timestamp-based annotation, segment playback,
speaker labeling, linguistic error classification and structured
human feedback.*


## Core Capabilities

### Translation & Localization Studio

- Grok 4.7 integration
- Multilingual translation
- Human translation correction
- Semantic accuracy evaluation
- Linguistic fluency assessment
- Cultural appropriateness evaluation
- Structured linguistic error classification
- Accept, correct and reject workflows
- Reviewer confidence scoring
- JSONL training dataset generation

### Voice & Audio Studio

- Browser-based microphone recording
- Audio file ingestion and playback
- Natural conversation and scripted speech collection
- Narration and voice acting samples
- Human transcription
- Automated speech recognition using Grok
- Automatic language detection
- Word-level timestamps when returned by the API

- Interactive audio waveform visualization
- Drag-to-select audio segments
- Timestamp-based segment annotation
- Independent segment playback
- Manual speaker identification
- Human-guided emotional tone classification
- Segment-level linguistic error annotation
- Persistent JSONL annotation storage

### Phonetics & Prosody Annotation

Human-guided evaluation of:

- Pronunciation
- Intonation
- Rhythm
- Fluency
- Naturalness
- Speech intelligibility
- Stress and emphasis
- Hesitation and repetition
- Background noise and overlapping speech

### Automated Audio Quality Analysis

Signal-processing measurements derived directly from audio recordings:

- Duration
- Sampling frequency
- Audio channels
- Peak amplitude
- RMS signal level
- Potential clipping
- Low-amplitude sample ratio

### Speech Recognition Evaluation

- Word Error Rate (WER)
- Character Error Rate (CER)
- Levenshtein edit distance
- Unicode-aware text normalization
- Human reference transcription
- AI transcription comparison
- Language identification analysis

### Human Feedback & Training Datasets

- Original model output preservation
- Human corrections and linguistic feedback
- Structured JSONL annotations
- Audio recording preservation
- SHA-256 sample identifiers
- Model provenance
- Review decisions
- Recording consent validation
- Human review confirmation

## Preliminary Experimental Observations

Initial exploratory testing was conducted using the Grok text and speech APIs.

| Experiment | Observation |
|---|---|
| English speech recognition | Successful transcription in initial tests |
| Low-resource language translation | Successfully generated native-script translations |
| Short low-resource speech sample | Incorrect language identification and approximate phonetic transcription |
| Longer low-resource speech sample | Incorrect language identification and substantial transcription errors |

These preliminary observations illustrate the distinction between multilingual text-generation capabilities and speech-recognition language coverage.

They also highlight the importance of qualified human linguistic feedback in identifying language misclassification, transcription errors and representation gaps.

These are exploratory observations from a small number of recordings, not a comprehensive or statistically validated benchmark.

## Architecture

```mermaid
flowchart TD
    A[Human Speech and Text] --> B[AI Evaluation Workbench]

    B --> C[Translation Studio]
    B --> D[Voice and Audio Studio]

    C --> E[Grok Text API]
    D --> F[Grok Speech API]
    D --> G[Audio Signal Analysis]
    D --> H[Interactive Waveform and Segment Selection]

    E --> I[Human Linguistic Evaluation]
    F --> I
    G --> I

    H --> J[Timestamped Segment Annotation]
    J --> K[Speaker, Tone and Error Labels]

    I --> L[WER and CER Analysis]
    I --> M[Human Corrections and Feedback]

    K --> N[Structured JSONL Datasets]
    L --> N
    M --> N

    classDef ai fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef human fill:#cffafe,stroke:#0891b2,color:#164e63
    classDef output fill:#dcfce7,stroke:#16a34a,color:#14532d

    class E,F ai
    class H,I,J,K,M human
    class N output
```

## Technology Stack

| Component | Technology |
|---|---|
| Application | Python, Streamlit |
| Foundation model | Grok 4.7 |
| Speech recognition | xAI Speech-to-Text API |
| Audio processing | NumPy, Python Wave |
| Evaluation | Levenshtein distance, WER, CER |
| Data representation | JSONL |
| Security | Environment variables, consent controls |
| Version control | Git |
| Interactive audio visualization | Altair, Pandas |

## Getting Started

### Clone the repository

```bash
git clone https://github.com/AlemMekru/small-data-big-voice-ai.git

cd small-data-big-voice-ai
```

### Create a virtual environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure xAI API access

Create a local `.env` file containing:

```env
XAI_API_KEY=your_api_key_here
```

Obtain an API key from https://console.x.ai/

Never commit API credentials to version control. API usage charges may apply.

### Launch the application

```bash
streamlit run app.py
```

Open http://localhost:8501

## Project Structure

```text
small-data-big-voice-ai/
├── app.py
├── grok.py
├── audio_quality.py
├── waveform.py
├── speech_review.py
├── speech_to_text.py
├── transcription_metrics.py
├── dataset_store.py
├── pages/
│   ├── 1_Translation_Studio.py
│   └── 2_Voice_Studio.py
├── requirements.txt
├── test_grok.py
├── README.md
├── LICENSE
└── .gitignore
```

## Responsible AI & Linguistic Inclusion

- Respect linguistic and cultural diversity.
- Preserve legitimate accent and dialect variations.
- Require human consent before storing or externally processing recordings.
- Keep private recordings and annotations outside version control.
- Distinguish human judgments from automated measurements.
- Preserve original AI outputs for reproducible evaluation.
- Avoid unsupported claims about language coverage and model performance.

## Research Directions

- Low-resource speech recognition
- Linguistic long-tail representation
- Human feedback verification
- Multilingual foundation model evaluation
- Language identification and native-script transcription
- Culturally grounded AI localization
- Data-efficient speech and language training
- Uncertainty-aware annotation quality assurance

## Roadmap

- Acoustic pitch and spectrogram visualization
- Multilingual text-to-speech evaluation
- Human preference dataset generation
- Inter-annotator agreement
- Reproducible multilingual benchmarks
- Adaptive human feedback verification

## Limitations

The current implementation is an initial research-oriented release. Speech API language coverage varies, automated audio quality analysis currently focuses on 16-bit PCM WAV recordings, and linguistic ratings depend on qualified human judgment.

WER and CER use general-purpose normalization and whitespace-based word segmentation. Language-specific evaluation methods may be required.

The platform generates structured training and evaluation datasets. It does not directly retrain proprietary foundation models.

Interactive waveform visualization and segment playback currently support 16-bit PCM WAV recordings. Speaker identification, emotional tone classification and segment-level linguistic annotations are human-guided.

## License

Apache License 2.0.

## Disclaimer

Small Data. Big Voice. is an independent open-source initiative and is not affiliated with, endorsed by or sponsored by xAI or any other foundation model provider.

---

## About the Author

**Alem Mekru** | Software Engineer & Applied AI Researcher

Based in British Columbia, Canada, I bring over 20 years of
professional software engineering and technology experience,
combined with academic specialization in artificial intelligence
and multilingual AI systems.

### Education & Professional Background

- **Ph.D. in Applied Artificial Intelligence** — Alma Mater Europaea, Europe (in progress)
- **MSc in Artificial Intelligence**
- **BSc in Computer Science**
- **20+ years of professional software engineering and technology experience**
- Former ICT Specialist — United Nations Development Programme (UNDP/UNV)
- Multilingual: English, French and Amharic

### Areas of Expertise

- Artificial Intelligence and Machine Learning
- Large Language Models and Foundation Models
- Multilingual Natural Language Processing
- Human-in-the-Loop AI Training and Evaluation
- Speech Recognition and Linguistic Annotation
- Enterprise Software Engineering
- Agentic AI and Autonomous Systems
- AI Integration and API Development

### Research Interests

- Low-resource and underrepresented language AI
- Multilingual foundation model evaluation
- Human feedback and training data quality assurance
- Speech recognition, phonetics and prosody
- Linguistic representation and cultural alignment
- Trustworthy and explainable AI
- Agentic AI and runtime verification

### Research Vision

As a multilingual software engineer and applied AI researcher,
I am committed to bridging the gap between advances in
artificial intelligence and the needs of linguistically
underrepresented communities.

I am particularly interested in improving the ability of
foundation models to understand, speak and communicate naturally
across languages through human-guided training, linguistic
evaluation and high-quality training data.

**Small Data. Big Voice.** reflects my commitment to developing
inclusive, trustworthy and accessible AI technologies that
respect humanity's linguistic and cultural diversity.

### Connect

[![GitHub](https://img.shields.io/badge/GitHub-AlemMekru-181717?logo=github&logoColor=white)](https://github.com/AlemMekru/)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Alem_Mekru-0077B5?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/alemmekru/)

📍 Greater Vancouver, British Columbia, Canada

---

# Small Data. Big Voice.

### AI for the Linguistic Frontier

**Every language deserves an intelligent voice.**