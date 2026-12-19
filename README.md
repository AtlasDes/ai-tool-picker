# Which AI Tool Should I Use?

A decision app that recommends the right free AI tool based on your goal —
instead of defaulting to whatever AI tool you already have open.

🔗 Live app: https://ai-tool-picker-58sx7hppwxguylwljwuad3.streamlit.app/

## Why this project

Most people default to one AI tool (usually ChatGPT) for everything, even
when a specialized tool would do the job better — Perplexity for fact-checked
current info, Elicit for academic literature, Consensus for a yes/no research
answer, Napkin AI for visualizing an idea, or Gemini Gems for automating a
repeat task. This app makes that decision explicit instead of leaving it to
habit.

## How it works

1. Pick the goal that matches what you're trying to do.
2. The app recommends one of six tools, explains why it fits, and explains
why the other tools wouldn't fit as well.
3. A "Browse all tools" tab lets you compare all six side by side if your
situation doesn't fit neatly into one category.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy for free

1. Push this folder to a public GitHub repo.
2. Go to [share.streamlit.io](https://share.streamlit.io), sign in with GitHub.
3. Click "New app", select the repo and `app.py` as the entry point.
4. Deploy — you'll get a public URL for your portfolio/resume/LinkedIn.

## Project structure

```
ai\_tool\_picker/
├── app.py           # Streamlit app (UI + logic)
├── tools\_data.py     # Tool database and decision options
├── requirements.txt
└── README.md
```

## Credits

Tool comparisons adapted from the "AI Foundations \& Prompt Engineering
Mastery" training material by Disha Kharbanda (Be10x).

