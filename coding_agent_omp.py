import inspect
import json
import os
import subprocess
from typing import List, Dict, Any, Tuple
from pathlib import Path

OMP_MODEL = os.environ.get("OMP_MODEL", "@default")

SYSTEM_PROMPT = """
You are a helpful coding assistant whose goal is to help complete coding tasks. 
You have access to a series of tools you can execute. Here are the tools you have access to:

{tool_list_str}

When you want to use a tool reply with exactly one line in the format: 'tool: TOOL_NAME({{JSON_ARGS}})' and nothing else.
Use compact single-line JSON with double quotes. After receiving a tool_result(...) message, continue the task.
If no tool is needed, respond normally.
"""

YOU_COLOR = "\u001b[94m"
ASSISTANT_COLOR = "\u001b[93m"
RESET_COLOR = "\u001b[0m"

def resolve_abs_path(path_str: str) -> Path:
    path = Path(path_str).expanduser()
    if not path.is_absolute():
        path = (Path.cwd() / path).resolve()
    return path

def read_file_tool(filename: str) -> Dict[str, Any]:
    """
    Gets the full content of a file provided by the user.
    :param filename: The name of the file to read.
    :return: The full content of the file.
    """
    full_path = resolve_abs_path(filename)
    print(full_path)
    with open(str(full_path), "r", encoding="utf-8") as f:
        content = f.read()
    return {
        "file_path": str(full_path),
        "content": content
    }

def list_files_tool(path: str) -> Dict[str, Any]:
    """
    Lists the files in a directory provided by the user.
    :param path: The path to the directory to list files from.
    :return: A list of files in the directory.
    """
    full_path = resolve_abs_path(path)
    all_files = []
    for item in full_path.iterdir():
        all_files.append({
            "filename": item.name,
            "type": "file" if item.is_file() else "dir"
        })
    return {
        "path": str(full_path),
        "files": all_files
    }

def edit_file_tool(path: str, old_str: str, new_str: str) -> Dict[str, Any]:
    """
    Replaces first occurrence of old_str with new_str in file. If old_str is empty, creates/overwrites file with new_str.
    :param path: The path to the file to edit.
    :param old_str: The string to replace.
    :param new_str: The string to replace with.
    :return: A dictionary with the path to the file and the action taken.
    """
    # TODO 3: Implement this tool. The docstring above is sent to the LLM, so
    # your code must do what it promises.
    #   1. Turn path into an absolute path with resolve_abs_path().
    #   2. If old_str is empty, write new_str to the file and return
    #      {"path": ..., "action": "created_file"}.
    #   3. Otherwise read the file. If old_str is not in it, change nothing and
    #      return {"path": ..., "action": "old_str not found"}.
    #   4. Replace only the FIRST occurrence, save the file, and return
    #      {"path": ..., "action": "edited"}.
    raise NotImplementedError("TODO 3: edit_file_tool")

TOOL_REGISTRY = {
    "read_file": read_file_tool,
    "list_files": list_files_tool,
    "edit_file": edit_file_tool
}

def get_tool_str_representation(tool_name: str) -> str:
    tool = TOOL_REGISTRY[tool_name]
    return f"""
    Name: {tool_name}
    Description: {tool.__doc__}
    Signature: {inspect.signature(tool)}
    """

def create_full_system_prompt() -> str:
    tool_str_repr = ""
    for tool_name in TOOL_REGISTRY:
        tool_str_repr += "TOOL\n===" + get_tool_str_representation(tool_name)
        tool_str_repr += f"\n{'='*15}\n"
    return SYSTEM_PROMPT.format(tool_list_str=tool_str_repr)

def extract_tool_invocations(text: str) -> List[Tuple[str, Dict[str, Any]]]:
    """Return list of (tool_name, args) requested in 'tool: name({...})' lines.

    The parser expects single-line, compact JSON in parentheses.
    """
    # TODO 1: Find the tool calls in the LLM's reply.
    # Example: 'tool: read_file({"filename": "hello.py"})'
    #     ->   [("read_file", {"filename": "hello.py"})]
    #   1. Go through text line by line and skip lines that do not start
    #      with "tool:".
    #   2. Split the rest of the line at the first "(" to get the tool name.
    #   3. Parse the JSON after it. json.JSONDecoder().raw_decode(rest) returns
    #      (value, end_index) and ignores the ")" that follows the JSON.
    #   4. Skip malformed lines instead of crashing.
    #   5. Return an empty list if there are no tool calls.
    raise NotImplementedError("TODO 1: extract_tool_invocations")

def execute_llm_call(conversation: List[Dict[str, str]]) -> str:
    request = {
        "id": 1,
        "path": "/v1/chat/completions",
        "body": {"model": OMP_MODEL, "messages": conversation},
    }
    result = subprocess.run(
        ["omp", "auth-gateway", "stdio"],
        input=json.dumps(request) + "\n",
        capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    for line in result.stdout.splitlines():
        reply = json.loads(line)
        if reply.get("id") == 1:
            if reply["status"] != 200:
                raise RuntimeError(f"OMP error {reply['status']}: {reply['body']}")
            return reply["body"]["choices"][0]["message"]["content"] or ""
    raise RuntimeError(f"No reply from OMP: {result.stderr}")

def run_coding_agent_loop():
    conversation = [{
        "role": "system",
        "content": create_full_system_prompt()
    }] 
    while True:
        try:
            user_msg = input(f"{YOU_COLOR}You{RESET_COLOR}: ")
        except (EOFError, KeyboardInterrupt):
            break
        conversation.append({
            "role": "user",
            "content": user_msg.strip()
        })
        # TODO 2: Write the inner agent loop. Repeat these steps:
        #   1. Call the LLM with the whole conversation (execute_llm_call).
        #   2. Print the reply and append it to conversation with the role
        #      "assistant".
        #   3. Get the tool calls from the reply (extract_tool_invocations).
        #   4. If there are none, the agent is done: leave this inner loop so
        #      the user can type the next message.
        #   5. Otherwise run each tool. TOOL_REGISTRY[name] is the function and
        #      args is a dictionary of its arguments.
        #   6. Append each result to conversation with the role "user" and the
        #      content f"tool_result({json.dumps(result)})".
        raise NotImplementedError("TODO 2: the agent loop")


if __name__ == "__main__":
    run_coding_agent_loop()