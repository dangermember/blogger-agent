# AI Blog Writer Agent

A multi-agent AI system that plans and writes technical blog posts using Google's AI Development Kit (ADK). This project is an implementation of the [Build an AI Agent with Google ADK](https://github.com/smithakolan/awesome-ai-agents/tree/main/build-ai-agent-google-adk) lesson.

## What Are AI Agents?

At the simplest level, an agent is software that doesn't just answer — it can decide and take action. Instead of generating a single response like a traditional chatbot, it:

1. **Reasons** about your request
2. **Acts** by calling tools or APIs
3. **Observes** the results
4. **Adjusts** based on what it learned

This cycle of reasoning, acting, observing, and adjusting is the foundation of how modern AI agents work.

## Agent Behavior Patterns

This project demonstrates **sequential and planning agent patterns**:

- **Sequential Agents**: Run step by step like an assembly line (Step 1 → Step 2 → Step 3). Predictable but rigid.
- **Planning Agents**: Pause to sketch a plan, then execute. For multi-step goals with dependencies (perfect for blog writing: plan outline → write content).

## Project Architecture

This blog writer agent uses a **hierarchical multi-agent approach**:

```
Root Agent (Blogger)
├── Blog Planner Agent
│   └── Creates a structured Markdown outline
└── Blog Writer Agent
    └── Produces final article from the outline
```

Plus robust variants with built-in validation:
- **RobustBlogPlanner**: Generates outlines with validation
- **RobustBlogWriter**: Writes content with quality checks

### Project Structure

```
my-first-agent/
├── agents/
│   ├── __init__.py                 # Module exports
│   ├── root_agent.py               # Root Blogger agent
│   ├── blog_planner.py             # Simple planner agent
│   ├── blog_writer.py              # Simple writer agent
│   ├── robust_blog_planner.py      # Validated planner
│   └── robust_blog_writer.py       # Validated writer
├── config.py                       # Configuration & environment
├── requirements.txt                # Dependencies
└── README.md                       # This file
```

## How It Works

1. **User submits a topic**
2. **BlogPlanner** creates a structured outline with:
   - Title and intro
   - 4-6 main sections with bullet points
   - Conclusion
3. **BlogWriter** produces the final article:
   - Targets software engineers as audience
   - Includes practical insights and code snippets
   - Follows the outline structure with proper Markdown formatting

## Setup

### Prerequisites

- Python 3.9+
- **Google AI API key** (from [Google AI Studio](https://ai.google.dev/))

### 1. Clone and Navigate to the Project

```bash
git clone https://github.com/dangermember/blogger-agent.git
cd blogger-agent
```

### 2. Set Up Environment Variables

Copy `.env.example` file in the project root to `.env`:

```bash
cp .env.example .env
```

Then in the created **.env** file replace **<Your API Key>** with the optained **Google AI API key** in the **[Prerequisites](#prerequisites)**

### 3. Install Dependencies

We recommend using a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Run the Agent

Start the ADK web interface:

```bash
adk web
```

Open your browser and navigate to the link provided (usually `http://127.0.0.1:8000`).

## Usage

Once the web interface is running:

1. in the chat Enter "generate a blog on <the topic you want the blog about>"
2. The agent will:
   - Call the planner to generate an outline
   - Call the writer to produce the full draft
   - Provide 3 alternate titles and 2 tweet-length hooks

Example topics:
- "Building scalable microservices with Kubernetes"
- "Advanced Python async patterns"
- "Database optimization techniques"

## Key Features

- **Multi-Agent Orchestration**: Root agent coordinates specialized planning and writing agents
- **Structured Output**: Agents produce validated Markdown content
- **Practical Focus**: Content is geared toward software engineers with real-world insights
- **Flexible Architecture**: Easily extend with new agents or validation layers

## Learning Outcomes

By implementing this project, you'll learn:

- ✅ How AI agents use reasoning and acting cycles
- ✅ Multi-agent orchestration patterns
- ✅ Tool usage and agent coordination
- ✅ Building with Google ADK
- ✅ Structured prompting for consistent outputs

## References

- [Build an AI Agent with Google ADK](https://github.com/smithakolan/awesome-ai-agents/tree/main/build-ai-agent-google-adk)
- [Google ADK Documentation](https://ai.google.dev/adk)

## License

Apache License 2.0
