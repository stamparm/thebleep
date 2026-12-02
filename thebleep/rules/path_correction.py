# -*- encoding: utf-8 -*-

"""`cat /ec/passwd` -> `cat /etc/passwd`. The spellcheck `cd_correction` does
for a directory you are moving into, done for a path you are only reading,
writing or naming on the command line.

    $ cat /ec/passwd
    cat: /ec/passwd: No such file or directory
    $ bleep
    No bleeps given                  <- `path_from_history` only recognises a
                                         path exactly as you typed it before,
                                         and this one never was

`cd_correction` walks a path a directory at a time, spellchecking each piece
against what is actually sitting in its parent -- `/ec` next to `etc`, `bin`,
`var` -- but only `cd` gets that treatment, by way of `@for_app('cd')`.
Everything else that fails on a path -- `cat`, `less`, `rm`, `vim` -- had
nothing but `path_from_history`, silent unless this exact path was typed
before.

Same walk, generalised, and asked of `thebleep.matching` rather than
`difflib`: the keyboard-aware distance `no_command` uses, so `/ec` reaches
`/etc` for the reason `sud` reaches `sudo`, and a segment with no single
plausible explanation -- or two equally plausible ones -- stops the walk
rather than guessing past it. Every segment but the last must still be a
directory to descend into; the last does not have to be, because `passwd` is
a file.

A relative name -- `cat READM.md`, `python3 mian.py`, `git add READNE.md` --
is walked from the working directory, but only when the program's own message
names it (`cat: READM.md: ...`, `cannot access 'somedirr'`, or python's
`'/home/me/mian.py'`), which says that is where it looked. A line that moves
first -- `cd`, `pushd`, `-C`, `--directory` -- looked somewhere else, and is
left alone.

"""

import os
import re
from pathlib import Path

from thebleep import matching
from thebleep.shells import shell
from thebleep.system import expanduser
from thebleep.utils import command_word_index, memoize, replace_argument

# `shlex.quote`'s idea of a character that needs quoting, minus the backslash:
# on Windows it is the path separator, so asking `shell.quote` -- POSIX rules
# -- about any path there wrapped `C:\Users\...` in quotes the user never
# typed. The path as typed already survived the shell once, unquoted; only a
# corrected segment can bring in a character that would not, and a space --
# `Program Files` -- is the one that actually happens.
_NEEDS_QUOTING = re.compile(r'[^\w@%+=:,./\\-]')

# Words that mean a relative name was looked up somewhere other than here.
_ELSEWHERE = frozenset(('cd', 'pushd', '-C', '--directory'))


def _closest(name, entries):
    """The one entry `name` is a plausible slip of, or `None`.

    More than one equally good candidate is exactly as uninformative as none,
    so both are refused the same way `no_command` refuses a tie it cannot
    break on its own.

    """
    ranked = matching.rank_with_distance(name, entries)
    slips = matching.plausible_slips(name, ranked)
    return slips[0] if len(slips) == 1 else None


def _walk(cwd, segments):
    """`cwd` plus `segments`, spellchecked one piece at a time, and the
    segments as corrected.

    `None` the moment a piece cannot be explained -- by being there already,
    or by being one plausible slip from something that is.

    """
    names = list(segments)
    for index, segment in enumerate(segments):
        if segment in ('', '.'):
            continue
        if segment == '..':
            cwd = cwd.parent
            continue

        candidate = cwd / segment
        if not candidate.exists():
            try:
                entries = [child.name for child in cwd.iterdir()]
            except OSError:
                return None
            found = _closest(segment, entries)
            if found is None:
                return None
            candidate = cwd / found
            names[index] = found

        last = index == len(segments) - 1
        if not last and not candidate.is_dir():
            return None
        cwd = candidate

    return cwd, names


def _fix(word):
    """The corrected path for `word`, or `None` if there is nothing to fix.

    Only an absolute or home-relative path is answerable this way: a bare
    `passwd` could be one slip from a hundred things depending on where the
    program would have looked for it, and no filesystem walk resolves that.

    Absolute is asked of `Path` rather than a leading `/`, because that is
    also how `C:\\Users\\...` answers: an `\\ec\\passwd` on Windows starts
    with a drive letter, not a slash, and never reached the walk below.

    """
    if not (Path(word).is_absolute() or word.startswith('~')):
        return None

    expanded = expanduser(word)
    if expanded.exists():
        return None

    root = Path(expanded.anchor)
    walked = _walk(root, expanded.relative_to(root).parts)
    if walked is None or walked[0] == expanded:
        return None

    return str(walked[0])


def _named(name, output):
    """Whether the program's message names `name`: quoted, or between colons
    the way `cat: READM.md: ...` does. A program's own name starts its line
    and is neither."""
    return bool(re.search(u"['‘`]{0}['’`]|: {0}:".format(re.escape(name)),
                          output))


def _fix_relative(word, output):
    """The corrected spelling of the relative name `word`, or `None`.

    Spelled as typed: `./`, `..` and a trailing separator stay where they
    were, and only the slipped pieces change.

    """
    if word.startswith('-') or _NEEDS_QUOTING.search(word):
        return None

    try:
        cwd = Path(os.getcwd())
    except OSError:  # the directory was removed from under the shell
        return None
    if not (_named(word, output) or _named(str(cwd / word), output)):
        return None
    if (cwd / word).exists():
        return None

    separator = '\\' if os.name == 'nt' and '\\' in word else '/'
    walked = _walk(cwd, re.split(r'[\\/]' if os.name == 'nt' else '/', word))
    if walked is None:
        return None
    fixed = separator.join(walked[1])
    return fixed if fixed != word else None


@memoize
def _fixed_argument(command):
    # A plain whitespace split, not `command.script_parts`. That goes through
    # `shlex`, which is POSIX quoting rules even on Windows and treats a
    # backslash as an escape character -- `C:\Users\you\ec\passwd` came back
    # as `C:Usersyouecpasswd`, no separators left to walk at all. Nothing
    # here needs shell-quote awareness; it needs the path as typed.
    parts = command.script.split()
    here = not any(part in _ELSEWHERE or part.startswith('--directory=')
                   for part in parts)
    start = command_word_index(parts)
    for index, part in enumerate(parts[1:], 1):
        fixed = _fix(part) or (here and index > start
                               and _fix_relative(part, command.output))
        if fixed:
            return part, fixed
    return None


def match(command):
    # git's pathspec wording is `git add`'s, `git rm`'s and `git stash`'s
    # "no such file". checkout's own, `... known to git`, is a branch
    # question and `git_checkout`'s. Both literals stay in this expression:
    # the rule pack reads them from here to skip the rule.
    return (('no such file or directory' in command.output.lower()
             or 'did not match any files' in command.output)
            and bool(command.script_parts)
            # `cd` already gets this, directory-only and with its own
            # `cd_mkdir` fallback; asking again here would just duplicate it.
            and (command_word_index(command.script_parts)
                 == len(command.script_parts)
                 or command.script_parts[command_word_index(
                     command.script_parts)] != 'cd')
            and bool(_fixed_argument(command)))


def get_new_command(command):
    word, fixed = _fixed_argument(command)
    if _NEEDS_QUOTING.search(fixed):
        fixed = shell.quote(fixed)
    return replace_argument(command.script, word, fixed)


# Behind `path_from_history`, at 800: a path you have actually used before is
# stronger evidence than one spellchecked against the filesystem just now.
priority = 900
