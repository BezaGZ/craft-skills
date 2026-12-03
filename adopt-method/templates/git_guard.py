#!/usr/bin/env python3
"""Git guard for agents (Bash PreToolUse hook).

Allows only git subcommands that read the repository; blocks the rest of git and any use
of `gh`. The owner runs writes in their own terminal.
Exit 2 = block (the stderr message is returned to Claude). Anything that cannot be
parsed is blocked. Use with "onFailure": "block" so a failure of the hook itself also
blocks.

Warning: this is a local aid, not a security boundary (Claude Code permissions
documentation). It only covers the Bash tool. The real barrier is branch protection on
the server.
"""
import json
import os
import re
import shlex
import sys

ALLOWED = {
    "status", "diff", "log", "show", "rev-parse", "for-each-ref", "ls-remote",
    "cat-file", "rev-list", "ls-files", "blame", "describe", "merge-base",
    "shortlog", "grep", "version", "help",
}
# Global git options that can run programs or change configuration.
FORBIDDEN_GLOBALS = {"-c", "--exec-path", "--config-env"}
GLOBALS_WITH_VALUE = {"-C", "--git-dir", "--work-tree", "--namespace"}
# Subcommand options that write files or run programs.
FORBIDDEN_OPTIONS = ("--output", "-O", "--open-files-in-pager", "--ext-diff")
READ_ONLY_BRANCH = {
    "--show-current", "--list", "-l", "-a", "--all", "-r", "--remotes",
    "-v", "-vv", "--verbose", "--contains", "--merged", "--no-merged", "--no-color",
}
# Commands that run the command they receive as an argument.
WRAPPERS = {"sudo", "env", "command", "exec", "nohup", "time", "nice", "timeout", "xargs"}
INTERPRETERS = {"sh", "bash", "zsh", "dash", "ksh", "eval"}
OPERATORS = {";", "&", "&&", "|", "||", "(", ")", "\n", "<", ">", ">>", "<<", "&>", ">&"}
SUBSTITUTION = re.compile(r"\$\(([^()]*)\)|`([^`]*)`")
ASSIGNMENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
MAX_DEPTH = 4


def block(reason):
    sys.stderr.write(
        "Blocked: " + reason + ". Agents only read git; "
        "hand the command to the project owner.\n"
    )
    sys.exit(2)


def check_branch(args):
    if any(a in ("--list", "-l") for a in args):
        return
    if all(a in READ_ONLY_BRANCH for a in args):
        return
    block("`git branch` is only allowed to list branches or show the current one")


def check_remote(args):
    if all(a in ("-v", "--verbose") for a in args):
        return
    if args and args[0] == "get-url":
        return
    block("`git remote` is only allowed to list remotes")


def check_git(args):
    i = 0
    while i < len(args):
        arg = args[i]
        name = arg.split("=", 1)[0]
        if name in FORBIDDEN_GLOBALS:
            block("the global option `" + name + "` can run programs")
        if arg in GLOBALS_WITH_VALUE:
            i += 2
            continue
        if arg.startswith("-"):
            i += 1
            continue
        break
    if i >= len(args):
        block("`git` without a subcommand")
    subcommand, rest = args[i], args[i + 1:]
    for arg in rest:
        if arg.startswith(FORBIDDEN_OPTIONS):
            block("the option `" + arg + "` writes files or runs programs")
    if subcommand == "branch":
        check_branch(rest)
        return
    if subcommand == "remote":
        check_remote(rest)
        return
    if subcommand not in ALLOWED:
        block("`git " + subcommand + "` is not in the read-only list")


def split_segments(text):
    lexer = shlex.shlex(text, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    segment = []
    for token in lexer:
        if token in OPERATORS:
            if segment:
                yield segment
            segment = []
        else:
            segment.append(token)
    if segment:
        yield segment


def check_segment(tokens, depth):
    i = 0
    while i < len(tokens) and ASSIGNMENT.match(tokens[i]):
        if tokens[i].startswith(("GIT_", "PAGER=")):
            block("git and pager variables are not allowed")
        i += 1
    while i < len(tokens):
        command = tokens[i]
        if "$" in command:
            block("a command given through a variable cannot be analyzed")
        name = os.path.basename(command)
        if name == "gh":
            block("`gh` is not allowed")
        if name == "git":
            check_git(tokens[i + 1:])
            return
        if name in INTERPRETERS:
            for arg in tokens[i + 1:]:
                if not arg.startswith("-"):
                    check_text(arg, depth + 1)
            return
        if name in WRAPPERS:
            i += 1
            while i < len(tokens) and (tokens[i].startswith("-") or ASSIGNMENT.match(tokens[i])):
                i += 1
            continue
        return


def check_text(text, depth=0):
    if depth > MAX_DEPTH:
        block("command nested too deeply")
    for match in SUBSTITUTION.finditer(text):
        check_text(match.group(1) or match.group(2) or "", depth + 1)
    flat = SUBSTITUTION.sub(" SUBSTITUTION ", text).replace("\n", " ; ")
    if "$(" in flat or "`" in flat:
        block("nested command substitution")
    try:
        for segment in split_segments(flat):
            check_segment(segment, depth)
    except ValueError:
        block("the command could not be parsed")


def main():
    try:
        data = json.load(sys.stdin)
        command = data["tool_input"]["command"]
    except Exception:
        block("unreadable hook input")
    if not isinstance(command, str):
        block("unreadable command")
    check_text(command)
    sys.exit(0)


if __name__ == "__main__":
    main()
