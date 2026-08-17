# AI Debugging Agent

A small, experimental AI coding agent built to explore **tool calling, agentic workflows, and debugging with free AI models**.

The project is intentionally minimal. It isn't meant to be a production-ready coding agent or a replacement for tools like a full IDE agent. Instead, it's a toy project for experimenting with the core ideas behind one.

## Setup & Usage

This project uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management. It requires **Python 3.14+**.

### 1. Clone the repository

```bash
git clone https://github.com/Vardan2210/ai-debugging-agent.git
cd ai-debugging-agent
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure your API key

The agent uses **OpenRouter** to access AI models. Create an API key through OpenRouter and add it to a `.env` file in the root of the repository.

```env
OPENROUTER_API_KEY=your_api_key_here
```

### 4. Run the agent

Pass the debugging task as a command-line argument:

```bash
uv run main.py "There is a bug in the calculator. Find it and fix it."
```

For more detailed output, use the `--verbose` flag:

```bash
uv run main.py "Find and fix the bug in the calculator." --verbose
```

The agent will then explore the included calculator project, inspect files, run Python code, make changes, and run the program again to verify its fix.

## What it does

The agent can explore a codebase, reason about a bug, and make changes to files using a small set of tools.

Currently, it can:

* List files and directories
* Read source files
* Run Python programs
* Write or overwrite files
* Investigate a bug
* Make a proposed fix
* Run the program again to see whether the fix worked

The basic workflow is roughly:

```text
User reports a bug
       ↓
Agent explores the project
       ↓
Reads relevant files
       ↓
Runs the program
       ↓
Investigates the failure
       ↓
Changes the code
       ↓
Runs it again
       ↓
Checks whether the bug is fixed
```

## Current limitations

This is **very much a toy / experimental implementation**.

At the moment, the agent only operates on the included dummy calculator project nested inside this repository. Its filesystem access and modification capabilities are intentionally limited to that project.

It has not been designed to safely operate on arbitrary repositories or real user projects.

There are also many things a production coding agent would need that this project currently doesn't have, including robust:

* Sandboxing
* Permission systems
* Tool-call validation
* File modification safeguards
* Command execution restrictions
* Error recovery
* Testing infrastructure
* Context management
* Security guardrails
* Protection against destructive or unintended changes

Because of this, **I don't recommend using this agent on actual projects or important codebases right now.** It's primarily an exploration project.

## Why I made it

The main goal of this project was to learn by building a very small version of an AI coding/debugging agent from scratch.

In particular, I wanted to experiment with:

* **Tool calling**
* Giving an AI model access to a filesystem
* Letting a model execute code
* Agentic loops
* Asking an AI model to investigate rather than simply answer
* Using free AI models for coding tasks
* Giving an agent enough context to diagnose a real program
* Having the model make changes and then verify those changes

Rather than trying to build a huge coding agent immediately, I wanted something small enough to understand end-to-end.

## The dummy project

The repository contains a deliberately simple calculator project that acts as the agent's current playground.

The agent can inspect that project, find the relevant code, run it, and make changes to it.

This keeps the experiment controlled and makes it easier to observe what the agent is actually doing.

## Architecture

The agent is intentionally simple.

At a high level, an AI model receives the user's request and can decide to call tools such as:

```text
list files
read file
run Python file
write file
```

The model uses the results of those tools to decide what to do next.

This creates a basic agent loop:

```text
┌──────────────┐
│ User request │
└──────┬───────┘
       ↓
┌──────────────┐
│   AI model   │
└──────┬───────┘
       ↓
┌──────────────┐
│ Tool call    │
└──────┬───────┘
       ↓
┌──────────────┐
│ Tool result  │
└──────┬───────┘
       │
       └──────────→ AI model
                       │
                       ↓
                 More tools
                 or final answer
```

The simplicity is intentional. The point is to explore the concept rather than hide everything behind a large framework.

## Status

**Experimental / toy project**

It works surprisingly well for the small debugging scenarios it was built around, but it should not be considered production software.

The current implementation is best thought of as a learning project and a foundation for experimenting with more capable agent architectures.

## Future ideas

Some things that could be explored in the future:

* Support for arbitrary repositories
* More programming languages
* Running test suites
* Better error handling
* Git integration
* Diff previews
* Safer file editing
* Sandboxed command execution
* More granular tool permissions
* Better planning and reasoning loops
* Automatic regression testing
* Support for additional AI providers/models

## Disclaimer

**Do not use this on important or production codebases.**

The agent currently has minimal safety mechanisms and lacks many of the guardrails required for safe autonomous code modification. It can read and modify files in its supported project, so mistakes made by the model can result in unintended changes.

For now, this project is for **experimentation, learning, and messing around with AI agents and tool calling**.

That's kind of the point.
