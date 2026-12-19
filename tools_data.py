# tools_data.py
# Tool database drawn from the AI Foundations & Prompt Engineering training
# material's comparison of research and visualization tools.

TOOLS = {
    "perplexity": {
        "name": "Perplexity",
        "goal": "Get a quick answer with sources, on current information",
        "best_for": "Fact-checking, current events, or any question where you need to know it's accurate and verifiable right now.",
        "differentiator": "Built natively on RAG (Retrieval-Augmented Generation) — it searches the web and cites sources for almost every answer, instead of generating from memory alone.",
        "why_not_others": "Elicit and Consensus are built for academic papers specifically, not general current-events questions. ChatGPT Deep Research is overkill for a quick fact-check — it takes 15-20 minutes.",
        "url": "https://www.perplexity.ai/",
    },
    "deep_research": {
        "name": "ChatGPT Deep Research",
        "goal": "Get a full, long-form research report on a complex question",
        "best_for": "When you need a written document — not just an answer — synthesizing many sources into one structured report with citations.",
        "differentiator": "Takes 15-20 minutes to autonomously browse the web and write a long-form, structured document, rather than giving a quick response.",
        "why_not_others": "Perplexity is faster but gives a shorter, more conversational answer, not a full report. Elicit and Consensus are for academic literature, not general web research.",
        "url": "https://chatgpt.com/",
    },
    "elicit": {
        "name": "Elicit",
        "goal": "Find and compare multiple academic research papers",
        "best_for": "Literature reviews, or when you need to find a large volume of credible academic papers and compare specific data points across them.",
        "differentiator": "Searches millions of academic papers and extracts specific data points into a structured comparison table, rather than just listing results.",
        "why_not_others": "Consensus gives a single yes/no answer rather than a comparison table. Perplexity and ChatGPT search the general web, not specifically academic literature.",
        "url": "https://elicit.com/",
    },
    "consensus": {
        "name": "Consensus",
        "goal": "Get a definitive, evidence-backed yes/no answer to a research question",
        "best_for": "When you need a clear answer to a scientific or academic question, backed by aggregated research, not a pile of papers to read yourself.",
        "differentiator": "Features a 'Consensus Meter' that analyzes papers and gives a Yes/No/Maybe answer based on scientific consensus.",
        "why_not_others": "Elicit is better if you want to browse and compare individual papers yourself. Perplexity isn't built for aggregating academic consensus specifically.",
        "url": "https://consensus.app/",
    },
    "napkin": {
        "name": "Napkin AI",
        "goal": "Turn text or an idea into a visual diagram",
        "best_for": "Converting a paragraph, explanation, or rough idea into a flowchart, mind map, or process diagram.",
        "differentiator": "Takes text you paste in and automatically generates visual frameworks — diagrams, flowcharts, and mind maps you can then customize.",
        "why_not_others": "None of the other five tools generate visuals — they're all for finding or writing text-based answers.",
        "url": "https://www.napkin.ai/",
    },
    "gemini_gems": {
        "name": "Gemini Gems",
        "goal": "Build a reusable AI assistant for a task you repeat often",
        "best_for": "Automating a recurring prompt or workflow (like a CO-STAR prompt coach, an order tracker, or a coaching assistant) so you don't rewrite instructions every time.",
        "differentiator": "Lets you save instructions, context, and knowledge files once into a reusable custom assistant, instead of re-explaining the task in every new chat.",
        "why_not_others": "The other five tools are for one-off research or visualization tasks. Gemini Gems is the only one built for creating something reusable.",
        "url": "https://gemini.google.com/gems/create",
    },
}

GOAL_OPTIONS = [(key, tool["goal"]) for key, tool in TOOLS.items()]
