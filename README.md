# Building a mini Claude Code

**English** | [ภาษาไทย](README.th.md)

In this lab, you build a small version of Claude Code in Python. When you
finish, you can ask it to read files and fix code, and it will do so.

A coding agent is an LLM, a few tools and a loop:

1. You type a request, such as `What is in hello.py?`
2. The LLM replies with text that asks for a tool:
   `tool: read_file({"filename": "hello.py"})`
3. Your Python code runs the tool and sends the result back to the LLM.
4. Steps 2 and 3 repeat until the LLM answers without asking for a tool.

The LLM never touches your files. Only your code does.

Most of the program is already written. You complete three parts of
`coding_agent_omp.py`:

| TODO | What you write | What it does |
|---|---|---|
| 1 | `extract_tool_invocations` | Finds the tool calls in the LLM's reply |
| 2 | The loop in `run_coding_agent_loop` | Runs the tools and sends the results back |
| 3 | `edit_file_tool` | Lets the agent change files |

You hand in `coding_agent_omp.py` and an explanation in `answer.md`. Your grade
is based on the explanation (see [Grading](#grading)).

## Step 1: Get ready

You need Python 3.9 or newer. There are no Python packages to install.

**On Windows**, use PowerShell for all commands, and type `python` wherever you
see `python3`.

1. Check your Python version:

   ```
   python3 --version
   ```

2. Fork this repository on GitHub. Then clone your fork:

   ```
   git clone https://github.com/YOUR_USERNAME/ai4swcon-building-claude-code.git
   cd ai4swcon-building-claude-code
   ```

3. Since Claude Pro subscription does not include API access, we cannot use it for this exercise. We will rely on the Gemini service provided by Chula via Oh My Pi (OMP). You do not need any AI subscription for this exercise. Start by installing OMP (Oh My Pi), which sends your messages to your selected Gemini model. Follow the
   [OMP setup guide](https://docs.google.com/document/d/19zc8dmwwQxGrRPYbtlwZHOHY7vP_Bjqw_ArqzRI80i0/edit?usp=sharing):
   read the overview, then complete the Mac or Windows tab. Skip the game
   exercise.

   Your `AUTH_TOKEN` is personal. Never put it in this repository.

4. OMP using Chula's Gemini model only works inside Chula's network. So, connect to the university network or VPN ([https://www.it.chula.ac.th/service/cunet-vpn-service/](https://www.it.chula.ac.th/service/cunet-vpn-service/)). Then check that OMP can reach the
   model:

   ```
   omp -p --model my-gateway/gemini-3.8-flash "Say hi"
   ```

   You should see a short reply. If not, see [Troubleshooting](#troubleshooting).

5. Choose the model for the lab. **Do this again whenever you open a new
   terminal.**

   Mac:

   ```
   export OMP_MODEL="my-gateway/gemini-3.8-flash"
   ```

   Windows:

   ```
   $env:OMP_MODEL = "my-gateway/gemini-3.8-flash"
   ```

## Step 2: Find the tool calls (TODO 1)

Open `coding_agent_omp.py` and read it from top to bottom. Then complete
`extract_tool_invocations`. Each TODO has step-by-step hints in the code.

To check your work, start `python3` in the repository folder and enter:

```python
from coding_agent_omp import extract_tool_invocations
extract_tool_invocations('tool: read_file({"filename": "hello.py"})')
extract_tool_invocations('Hello!')
extract_tool_invocations('tool: read_file(oops')
```

You should see:

```
[('read_file', {'filename': 'hello.py'})]
[]
[]
```

Type `exit()` to leave Python. If you change your code, start Python again
before you repeat the check.

## Step 3: Write the agent loop (TODO 2)

1. Complete the inner loop in `run_coding_agent_loop`.
2. Create a practice folder containing a file with a typo. The agent edits files
   without asking, so **always run it in this folder**.

   Mac:

   ```
   mkdir practice
   cd practice
   echo "pritn('hi')" > hello.py
   ```

   Windows:

   ```
   mkdir practice
   cd practice
   Set-Content -Encoding ascii hello.py "pritn('hi')"
   ```

3. Start your agent from the practice folder:

   ```
   python3 ../coding_agent_omp.py
   ```

4. At the `You:` prompt, ask: `What is in hello.py?`

The agent should call `read_file` and then answer. Press Ctrl+C at the `You:`
prompt to quit.

## Step 4: Let the agent edit files (TODO 3)

1. Complete `edit_file_tool`.
2. Start your agent again from the practice folder.
3. Ask: `Fix the typo in hello.py`
4. Open `hello.py`. It should now say `print('hi')`.

You have built a working coding agent.

## Step 5: Submit

1. Fill in `answer.md`. Explain in your own words how your version of Claude
   Code works. One paragraph is enough if it is detailed. Also say what help you
   used.
2. Go back to the repository folder with `cd ..`, then commit and push:

   ```
   git add coding_agent_omp.py answer.md
   git commit -m "Complete the lab"
   git push
   ```

3. Open your fork on GitHub and check that your code and answer are there.
4. Submit the URL of your fork to MyCourseVille. It looks like
   `https://github.com/YOUR_USERNAME/ai4swcon-building-claude-code`.

## Grading

The lab is worth 10 points, based on the quality of your answer in `answer.md`.

| Your answer | Points |
|---|---:|
| Good and detailed | 10 |
| Short, without a detailed explanation | 5 |
| No answer | 0 |

## If you get stuck

Try each TODO yourself first. Reread the hints, print the values you are working
with, and ask your instructor or a classmate about the general idea.

If you really cannot continue, look at the
[solution](solution/coding_agent_omp.py):

1. Look only at the TODO you are stuck on.
2. Close the file and write the code yourself.
3. Make sure you can explain what each line does.
4. In `answer.md`, say which TODOs you used the solution for.

Your code does not have to look like the solution. There is more than one
correct way to write it.

## Troubleshooting

| Problem | What to try |
|---|---|
| `OMP error 502` with `403` in the message | Connect to the university network or VPN and try again. |
| `omp` is not found | Open a new terminal. If that fails, repeat the install steps in the OMP setup guide. |
| `NotImplementedError: TODO ...` | You have reached a part you have not written yet. |
| Windows: `python` is not found, or it opens the Microsoft Store | Install Python from [python.org](https://www.python.org/downloads/), tick "Add python.exe to PATH", and open a new PowerShell window. |
| Windows: `UnicodeDecodeError` when the agent reads `hello.py` | The file was saved in the wrong encoding. Create it again with the `Set-Content` command in Step 3. |

## Want to do more?

These are optional.

- Ask the agent to read a file that does not exist. The program crashes. Send
  the error back to the LLM as a `tool_result` instead, and see how it reacts.
- Ask the user for approval before `edit_file` changes a file.
- Add a `run_command` tool that asks for approval before running a command.

## Rules

- **Work alone.** You may discuss general concepts, but do not share, copy or
  publicly post solutions. Submitting your own fork is fine.
- **You may use AI, but say how.** Review and test the code it gives you. You
  must be able to explain it.

See the course syllabus for the full policies.

## About this lab

| | |
|---|---|
| Course | 2110508 Artificial Intelligence and Tools for Software Construction (ปัญญาประดิษฐ์และเครื่องมือเพื่อการสร้างซอฟต์แวร์) |
| Semester | Second semester, academic year 2569 (2026) |
| Department | Computer Engineering, Faculty of Engineering, Chulalongkorn University |
| Instructor | Dr. Chaiyong Ragkhitwetsagul |
| Related topic | Week 1: AI for software construction (how LLMs generate code, CLI agents) |
| Learning outcome | CLO1: Explain concepts of AI tools and techniques for software construction |

Adapted from the week 1 example of
[The Modern Software Developer](https://themodernsoftware.dev/).
