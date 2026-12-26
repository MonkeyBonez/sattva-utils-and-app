#!/bin/bash
# PreToolUse hook: Claude plans and verifies; Copilot edits code. Exit 2 blocks the call.
# Start Claude with DELEGATE_ONLY=0 to turn this off.
[ "${DELEGATE_ONLY:-1}" = "0" ] && exit 0
exec python3 -c '
import json, os, re, shlex, sys
e = json.load(sys.stdin)
tool, inp, cwd = e.get("tool_name"), e.get("tool_input") or {}, e.get("cwd") or os.getcwd()
root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)

def protected(p):
    p = os.path.realpath(os.path.join(cwd, os.path.expanduser(p)))
    inside = p.startswith(root + os.sep)
    return inside and not p.endswith(".md") and "/.claude/" not in p

def bash_writes(cmd):
    try:
        lex = shlex.shlex(cmd, posix=True, punctuation_chars="<>|&;()\n")
        lex.whitespace, lex.whitespace_split, lex.commenters = " \t\r", True, ""
        t = list(lex)
    except ValueError:
        t = re.findall(r">>?|[^\s>]+", cmd)
    for i, w in enumerate(t):
        rest = []
        for x in t[i + 1:]:
            if re.fullmatch(r"[|&;()<>\n]+", x): break
            rest.append(x)
        if re.fullmatch(r"&?>>?\|?", w) and rest and protected(rest[0]): return True
        if w == "tee" and any(protected(x) for x in rest if x[0:1] != "-"): return True
        if w in ("sed", "perl") and any(re.match(r"-[a-zA-Z]*i|--in-place", x) for x in rest) and protected(rest[-1]): return True
        if w == "git" and "apply" in rest[:3]: return True
    return False

if tool == "Bash": bad = bash_writes(inp.get("command", ""))
else: bad = protected(inp.get("file_path") or inp.get("notebook_path") or "")
if bad:
    print("Blocked: execution goes to Copilot via the second-opinion ask tool (MAI Code 2.1). Delegate with a brief.", file=sys.stderr)
    sys.exit(2)
'
