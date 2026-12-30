# ai4swcon-building-claude-code
An exercise to understand the minimal version of Claude Code (or any coding agent) using OMP (Oh My Pi).


A coding agent is an LLM, a few tools, and a loop. The LLM never touches your files. It replies with text such as `tool: read_file({"filename": "hello.py"})`, your Python code runs the tool, and the result goes back to the LLM. This repeats until the LLM answers without asking for a tool.

In this lab, you will write the parts that make this work. OMP is used only to send messages to the model. Chula has an AI service that allows you to use OMP with underlying Gemini models so you don't need to have any AI subscription for this exercise.

## Course

This lab is part of **2110508 Artificial Intelligence and Tools for Software Construction** (ปัญญาประดิษฐ์และเครื่องมือเพื่อการสร้างซอฟต์แวร์).

| | |
|---|---|
| Semester | Second semester, academic year 2569 (2026) |
| Department | Computer Engineering, Faculty of Engineering, Chulalongkorn University |
| Instructor | Dr. Chaiyong Ragkhitwetsagul |
| Related topic | Week 1: AI for software construction (how LLMs generate code, CLI agents) |
| Learning outcome | CLO1: Explain concepts of AI tools and techniques for software construction |

Course rules that apply to this lab:

- **Individual work:** assignments are individual unless stated otherwise. You may discuss general concepts, but do not share, copy or publicly post solutions. Submitting your own fork as described below is fine.
- **Using AI:** You may use AI tools if you disclose how you used them. Review and test the code, and be able to explain it.

See the course syllabus for the full policies.

## Setup

You need Python 3.9 or newer. No Python packages need to be installed. To check your version, run `python3 --version` on Mac or `python --version` on Windows.

**On Windows**, use PowerShell for all commands in this lab, and type `python` wherever you see `python3`.

1. Fork this repository first. Click **Fork** at the top right of the [repository page](https://github.com/lab-cursor/ai4swcon-building-claude-code), then clone your fork, replacing `YOUR_USERNAME` with your GitHub username:

   ```
   git clone https://github.com/YOUR_USERNAME/ai4swcon-building-claude-code.git
   cd ai4swcon-building-claude-code
   ```

   Do all your work in this folder.

2. Follow the instructions in **[OMP setup guide](https://docs.google.com/document/d/19zc8dmwwQxGrRPYbtlwZHOHY7vP_Bjqw_ArqzRI80i0/edit?usp=sharing)** to install OMP and connect it to the model. Read the overview, then complete the steps in the Mac or Windows tab. You do not need the game exercise in that document.

   Your `AUTH_TOKEN` is personal. Never put it in this repository.

3. Connect to the university network or VPN, then check that OMP can reach the model:

   ```
   omp -p --model my-gateway/gemini-3.8-flash "Say hi"
   ```

4. Choose the model for the lab. Do this again whenever you open a new terminal. On Mac:

   ```
   export OMP_MODEL="my-gateway/gemini-3.8-flash"
   ```

   In Windows PowerShell:

   ```
   $env:OMP_MODEL = "my-gateway/gemini-3.8-flash"
   ```

## Exercise

Open `coding_agent_omp.py` and read it from top to bottom. Then complete the three TODOs in this order. Each one has step-by-step hints in the code.

### TODO 1: `extract_tool_invocations`

Find the tool calls in the LLM's reply. To check your work, start `python3` in this folder and enter:

```python
from coding_agent_omp import extract_tool_invocations
extract_tool_invocations('tool: read_file({"filename": "hello.py"})')
extract_tool_invocations('Hello!')
extract_tool_invocations('tool: read_file(oops')
```

You should see `[('read_file', {'filename': 'hello.py'})]`, then `[]` twice.

### TODO 2: the agent loop

Write the inner loop in `run_coding_agent_loop`. The agent edits files without asking, so always run it in a practice folder.

On Mac:

```
mkdir practice
cd practice
echo "pritn('hi')" > hello.py
python3 ../coding_agent_omp.py
```

In Windows PowerShell:

```
mkdir practice
cd practice
Set-Content -Encoding ascii hello.py "pritn('hi')"
python ../coding_agent_omp.py
```

Ask: `What is in hello.py?` The agent should call `read_file` and then answer. Press Ctrl+C at the `You:` prompt to quit.

### TODO 3: `edit_file_tool`

Give the agent the ability to change files. In the practice folder, ask: `Fix the typo in hello.py`. Then open the file and check that it was fixed.

## If you get stuck

Try each TODO yourself first. Reread the hints, print the values you are working with, and ask your instructor or a classmate about the general idea.

If you really cannot continue, you can look at the complete program in [`solution/coding_agent_omp.py`](solution/coding_agent_omp.py). To learn the most from it:

1. Look only at the TODO you are stuck on.
2. Close the file and write the code yourself.
3. Make sure you can explain what each line does.
4. When you submit, say which TODOs you used the solution for.

Your code does not have to look like the solution. There is more than one correct way to write it.

## Submission

1. In the `answer.md` file, add your own explanation of how your version of Claude Code works. It can be only 1 paragraph.
2. Commit your code and `answer.md`, then push them to your fork:

   ```
   git add coding_agent_omp.py answer.md
   git commit -m "Complete the lab"
   git push
   ```

3. Open your fork on GitHub and check that your latest code and answer are there.
4. Submit the URL of your fork to MyCourseVille. It looks like `https://github.com/YOUR_USERNAME/ai4swcon-building-claude-code`.

## Extensions

- Ask the agent to read a file that does not exist. The program crashes. Send the error back to the LLM as a `tool_result` instead, and see how it reacts.
- Ask the user for approval before `edit_file` changes a file.
- Add a `run_command` tool that asks for approval before running a command.

## Troubleshooting

| Problem | What to try |
|---|---|
| `OMP error 502` with `403` in the message | Connect to the university network or VPN and try again. |
| `omp` is not found | Open a new terminal. If that fails, repeat the install steps in the OMP setup guide. |
| Windows: `python` is not found, or it opens the Microsoft Store | Install Python from [python.org](https://www.python.org/downloads/), tick "Add python.exe to PATH", and open a new PowerShell window. |
| Windows: `UnicodeDecodeError` when the agent reads `hello.py` | The file was saved in the wrong encoding. Create it again with the `Set-Content` command in TODO 2. |
| `NotImplementedError: TODO ...` | You have reached a part you have not written yet. |

## Credit

Adapted from the week 1 example of [The Modern Software Developer](https://themodernsoftware.dev/).
