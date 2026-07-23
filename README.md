# AI Blog Writer Agent

A hierarchical multi-agent AI system that plans and writes technical blog posts using Google's AI Development Kit (ADK). This project is an implementation of the [Build an AI Agent with Google ADK](https://github.com/smithakolan/awesome-ai-agents/tree/main/build-ai-agent-google-adk) lesson.

## What Are AI Agents?

At the simplest level, an AI agent is software that doesn't just answer questions, it can reason, make decisions, and take action. Instead of generating a single response like a traditional chatbot, an AI agent typically follows this cycle:

1. **Reason** about the user's request.
2. **Act** by calling tools or APIs.
3. **Observe** the results.
4. **Adjust** its next steps based on what it learned.

This reasoning–action loop is the foundation of how modern AI agents solve complex tasks.

## Agent Behavior Patterns

This project demonstrates two common AI agent patterns:

- **Sequential Agents**: Execute tasks in a fixed order (Step 1 → Step 2 → Step 3). This approach is predictable and easy to understand but less flexible.
- **Planning Agents**: Create an execution plan before performing the task. This pattern is ideal for multi-step workflows with dependencies, such as planning a blog outline before writing the article.

## Project Architecture

This project follows a **hierarchical multi-agent architecture**:

```text
Root Agent (Blogger)
├── Blog Planner Agent
│   └── Creates a structured Markdown outline
└── Blog Writer Agent
    └── Produces the final blog article
```

The project also includes more robust agent implementations with built-in validation:

- **RobustBlogPlanner** – Generates validated blog outlines.
- **RobustBlogWriter** – Produces high-quality articles with additional validation.

### Project Structure

```text
blogger-agent/
├── agents/
│   ├── __init__.py                 # Module exports
│   ├── root_agent.py               # Root Blogger agent
│   ├── blog_planner.py             # Blog planner agent
│   ├── blog_writer.py              # Blog writer agent
│   ├── robust_blog_planner.py      # Planner with validation
│   └── robust_blog_writer.py       # Writer with validation
├── config.py                       # Configuration and environment settings
├── requirements.txt                # Project dependencies
└── README.md                       # Project documentation
```

## How It Works

1. The user provides a blog topic.
2. The **Blog Planner Agent** generates a structured Markdown outline containing:
   - A title
   - An introduction
   - Four to six main sections with key talking points
   - A conclusion
3. The **Blog Writer Agent** uses the outline to generate a complete Markdown article that:
   - Targets software engineers as the primary audience
   - Includes practical explanations and code examples where appropriate
   - Follows the planned structure
   - Produces three alternative titles and two tweet-length hooks

## Setup

### Prerequisites

- Python 3.9 or later
- A **Google AI API key** from [Google AI Studio](https://ai.google.dev/)

### 1. Clone the Repository

```bash
git clone https://github.com/dangermember/blogger-agent.git
cd blogger-agent
```

### 2. Configure Environment Variables

Copy the `.env.example` file in the project root to a new file named `.env`:

```bash
cp .env.example .env
```

Open the newly created `.env` file and replace **`<Your API Key>`** with your **Google AI API key** obtained in the **[Prerequisites](#prerequisites)** section.

### 3. Install Dependencies

It is recommended to use a Python virtual environment.

```bash
python -m venv .venv
```

Activate the virtual environment:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

### 4. Run the Agent

From the project root, start the ADK web interface:

```bash
adk web
```

Open the URL displayed in the terminal (typically `http://127.0.0.1:8000`) in your browser.

## Usage

Once the web interface is running:

1. In the chat, enter:

   ```text
   generate a blog on <topic>
   ```

2. The root agent will:
   - Generate a structured blog outline.
   - Pass the outline to the writer agent.
   - Produce the complete Markdown article.
   - Generate three alternative titles.
   - Generate two tweet-length hooks.

### Example Topics

- `Building scalable microservices with Kubernetes`
- `Advanced Python async patterns`
- `Database optimization techniques`
- `Getting started with event-driven architecture`
- `Modern Python dependency management`

## Key Features

- **Hierarchical Multi-Agent Architecture** – A root agent orchestrates specialized planner and writer agents.
- **Planning-Based Workflow** – Separates planning from content generation for more consistent results.
- **Structured Markdown Output** – Produces clean, well-organized technical articles.
- **Developer-Focused Content** – Optimized for software engineers with practical insights and code examples.
- **Extensible Design** – Easily add new agents, tools, or validation layers.

## Learning Outcomes

By completing this project, you will learn how to:

- ✅ Build AI agents with Google ADK
- ✅ Design hierarchical multi-agent systems
- ✅ Separate planning from execution
- ✅ Coordinate multiple specialized agents
- ✅ Produce structured outputs using prompt engineering

## Troubleshooting

### `adk: command not found`

Make sure:

- Your virtual environment is activated.
- The project dependencies have been installed successfully.

### `404 NOT_FOUND` or model not found

Verify that:

- Your `.env` file contains a valid Google AI API key.
- The configured model is supported by your installed version of Google ADK.

### Authentication errors

Ensure your Google AI API key is valid and correctly configured in the `.env` file.

## References

- [Build an AI Agent with Google ADK](https://github.com/smithakolan/awesome-ai-agents/tree/main/build-ai-agent-google-adk)
- [Google ADK Documentation](https://ai.google.dev/adk)
- [Google AI Studio](https://ai.google.dev/)

## License

This project is licensed under the Apache License 2.0.