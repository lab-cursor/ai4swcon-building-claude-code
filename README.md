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
`coding_agent.py`:

| TODO | What you write | What it does |
|---|---|---|
| 1 | `extract_tool_invocations` | Finds the tool calls in the LLM's reply |
| 2 | The loop in `run_coding_agent_loop` | Runs the tools and sends the results back |
| 3 | `edit_file_tool` | Lets the agent change files |

You then use your agent to create a small game, `guess.py`.

You hand in `coding_agent.py`, `guess.py` and an explanation in `answer.md`. Your
grade is based on the explanation and the game (see [Grading](#grading)).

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

3. Choose **one** way to run the LLM, then follow its section below:

   | Option | Where the LLM runs | What you need | Cost |
   |---|---|---|---|
   | [A: OMP](#option-a-omp-with-chulas-gemini) (default) | Chula's Gemini service | Chula network or VPN | Free for you |
   | [B: OpenAI](#option-b-openai-api-key) | OpenAI's servers | An OpenAI API key | You pay per use |
   | [C: Ollama](#option-c-ollama-local) | Your own computer | About 5 GB of disk space, and 8 GB of memory or more | Free |

   If you are not sure, choose option A. The TODOs are the same for all three,
   and your choice does not affect your grade. A Claude Pro subscription does
   not include API access, so you cannot use it for this lab.

The settings below last only until you close the terminal. **Set them again
whenever you open a new terminal.**

### Option A: OMP with Chula's Gemini

You do not need any AI subscription for this option. OMP (Oh My Pi) sends your
messages to a Gemini model provided by Chula.

1. Install OMP with the
   [OMP setup guide](https://docs.google.com/document/d/19zc8dmwwQxGrRPYbtlwZHOHY7vP_Bjqw_ArqzRI80i0/edit?usp=sharing):
   read the overview, then complete the Mac or Windows tab. Skip the game
   exercise.

   Your `AUTH_TOKEN` is personal. Never put it in this repository.

2. This model only works inside Chula's network. Connect to the university
   network or [VPN](https://www.it.chula.ac.th/service/cunet-vpn-service/), then
   check that OMP can reach the model:

   ```
   omp -p --model gemini-4-argon "Say hi"
   ```

   You should see a short reply. If not, see [Troubleshooting](#troubleshooting).

3. Choose the provider and the model.

   Mac:

   ```
   export LLM_PROVIDER="omp"
   export OMP_MODEL="gemini-4-argon"
   ```

   Windows:

   ```
   $env:LLM_PROVIDER = "omp"
   $env:OMP_MODEL = "gemini-4-argon"
   ```

### Option B: OpenAI API key

The API is billed separately from ChatGPT. A ChatGPT subscription does not
include it.

1. Create a key on the [API keys page](https://platform.openai.com/api-keys).
   Your account needs API credit.

   Your API key is personal, and anyone who has it can spend your money. Never
   put it in your code or in this repository.

2. Choose the provider and set your key.

   Mac:

   ```
   export LLM_PROVIDER="openai"
   export OPENAI_API_KEY="YOUR_KEY"
   ```

   Windows:

   ```
   $env:LLM_PROVIDER = "openai"
   $env:OPENAI_API_KEY = "YOUR_KEY"
   ```

The lab uses `gpt-6-luna`, a low-cost model. To use another
[model](https://developers.openai.com/api/docs/models), set `OPENAI_MODEL` in
the same way.

### Option C: Ollama (local)

Ollama runs the LLM on your own computer. After the download, it works without
the internet. Small local models are slower and make more mistakes than the
models in options A and B.

1. Install [Ollama](https://ollama.com/download) and open it. It must be running
   while you use your agent.

2. Download the model (4.7 GB) and check that it works:

   ```
   ollama pull qwen2.5-coder:7b
   ollama run qwen2.5-coder:7b "Say hi"
   ```

3. Choose the provider and the model.

   Mac:

   ```
   export LLM_PROVIDER="ollama"
   export OLLAMA_MODEL="qwen2.5-coder:7b"
   ```

   Windows:

   ```
   $env:LLM_PROVIDER = "ollama"
   $env:OLLAMA_MODEL = "qwen2.5-coder:7b"
   ```

If your computer is too slow, try `qwen2.5-coder:3b` (1.9 GB). It is less
accurate.

## Step 2: Find the tool calls (TODO 1)

Open `coding_agent.py` and read it from top to bottom. Then complete
`extract_tool_invocations`. Each TODO has step-by-step hints in the code.

To check your work, start `python3` in the repository folder and enter:

```python
from coding_agent import extract_tool_invocations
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
   python3 ../coding_agent.py
   ```

4. At the `You:` prompt, ask: `What is in hello.py?`

The agent should call `read_file` and then answer. If it fails before it replies,
check your settings from Step 1. Press Ctrl+C at the `You:`
prompt to quit.

## Step 4: Let the agent edit files (TODO 3)

1. Complete `edit_file_tool`.
2. Start your agent again from the practice folder.
3. Ask: `Fix the typo in hello.py`
4. Open `hello.py`. It should now say `print('hi')`.

You have built a working coding agent.

## Step 5: Create a game with your agent

Now use the agent you built to write a new program: a number guessing game.

1. Start your agent again from the practice folder.
2. Copy this prompt and paste it at the `You:` prompt:

   ```
   I want to create a game. It's a number guessing game. A number between 1 and 100 is randomly chosen. Then, let the user guess. After each guess, the program tells the user whether the guess is correct (stop), too low (continue), or too high (continue). Show me the plan to write this program in Python.
   ```

3. Read the plan. If you want something different, tell the agent what to change.
   Asking for a plan first lets you catch mistakes before any code is written.
4. When you are happy with the plan, ask the agent to write the program:

   ```
   The plan looks good. Write the program in guess.py
   ```

   The agent should call `edit_file` to create `guess.py`. If it only shows you
   the code, ask it to save the code in `guess.py`.

5. Your agent has no tool to run programs, so you test the game yourself. Press
   Ctrl+C to quit the agent, then play:

   ```
   python3 guess.py
   ```

   Check that the game says when a guess is too low or too high, and that it
   stops when you guess correctly.

6. If something is wrong, start your agent again, tell it to read `guess.py`, and
   describe the problem.

You hand in this game after you add one more feature in Step 6.

## Step 6: Add a feature with your agent

Real projects change after the first version. Use your agent to add a feature to
your game: it asks for the player's name and displays it.

1. Start your agent again from the practice folder. It does not remember your
   earlier sessions, so the prompt must tell it which file to read.
2. Paste this prompt at the `You:` prompt:

   ```
   Read guess.py. Then change it to ask for the player's name at the start, and show the name in the message when the player wins.
   ```

   The agent should call `read_file` first, then `edit_file` to change only the
   parts that need it.

3. Press Ctrl+C to quit the agent, then play the game again:

   ```
   python3 guess.py
   ```

   Check that the game asks for your name, shows it when you win, and still
   works as it did before.

4. If something is wrong, start your agent again and ask it to fix the problem.

Before you submit, check your game against the list in [Grading](#grading).

## Step 7: Submit

1. Fill in `answer.md`. Explain in your own words how your version of Claude
   Code works. One paragraph is enough if it is detailed. Also say what help you
   used.
2. Go back to the repository folder and copy your game into it. Git ignores the
   `practice` folder, so a game left there is not submitted:

   ```
   cd ..
   cp practice/guess.py guess.py
   ```

   If you change the game later, copy it again.

3. Commit and push:

   ```
   git add coding_agent.py guess.py answer.md
   git commit -m "Complete the lab"
   git push
   ```

4. Open your fork on GitHub and check that `coding_agent.py`, `guess.py` and
   `answer.md` are there.
5. Submit the URL of your fork to MyCourseVille. It looks like
   `https://github.com/YOUR_USERNAME/ai4swcon-building-claude-code`.

## Grading

The lab is worth 10 points: 5 for your answer and 5 for your game.

| Your answer in `answer.md` | Points |
|---|---:|
| Good and detailed | 5 |
| Short, without a detailed explanation | 2.5 |
| No answer | 0 |

| Your game in `guess.py` | Points |
|---|---:|
| Works and does everything in the list below | 5 |
| Runs, but something in the list is missing or wrong | 2.5 |
| Missing, or does not run | 0 |

Your game must run with `python3 guess.py` and do all of the following:

- Ask for the player's name at the start.
- Choose a random number between 1 and 100.
- Let the player guess, and say whether each guess is too low, too high or
  correct.
- Continue after a wrong guess, and stop after the correct one.
- Show the player's name when the player wins.

## If you get stuck

Try each TODO yourself first. Reread the hints, print the values you are working
with, and ask your instructor or a classmate about the general idea.

If you really cannot continue, look at the
[solution](solution/coding_agent.py):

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
| `Unknown LLM_PROVIDER` | Set `LLM_PROVIDER` to `omp`, `openai` or `ollama`. |
| The agent uses the wrong LLM | You may have opened a new terminal. Set the variables from Step 1 again. |
| `OPENAI_API_KEY is not set` or `openai error 401` | Set `OPENAI_API_KEY` again and check that you copied the whole key. |
| `openai error 429` | Your account has no API credit, or you sent too many requests. Read the message, then check your credit or wait a minute. |
| Mac: `CERTIFICATE_VERIFY_FAILED` | Open the Python folder in Applications and run `Install Certificates.command`. |
| `Cannot connect to http://localhost:11434` | Ollama is not running. Open the Ollama app and try again. |
| `ollama error 404` | Download the model with `ollama pull`, and check that `OLLAMA_MODEL` has the same name. |
| Ollama: the agent answers without using a tool | Small models do not always follow the format. Ask again, restart the agent, or use a larger model. |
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
