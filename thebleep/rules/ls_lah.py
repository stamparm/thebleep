# -*- encoding: utf-8 -*-

# Appends -lah when ls ran but showed nothing hidden
#
# Example:
# > ls
# file.txt
from thebleep.utils import (command_word_index, for_app, raw_script_parts,
                            replace_command_word)

# The ways an `ls` says it failed rather than listed. A rule that answers any
# output at all was answering these too:
#
#     $ ls /nonexistent-dir-xyz
#     ls -lah /nonexistent-dir-xyz
#
# -- more flags offered to a command that had just said the argument was not
# there. Hidden files were never the question, and rerunning it fails again.
_FAILURES = ('cannot access',
             'No such file or directory',
             'Not a directory')


@for_app('ls')
def match(command):
    # `ls` alone: in `ls | grpe notes` the listing is not what failed, and
    # `ls -lah | grpe notes` was offered for it.
    if len(command.command_model.segments) > 1:
        return False
    start = command_word_index(command.script_parts)
    if start == len(command.script_parts) or any(
            part.startswith('-') for part in command.script_parts[start + 1:]):
        return False

    return not any(failure in command.output
                   for failure in _FAILURES)


def get_new_command(command):
    raw_parts = raw_script_parts(command.script)
    start = command_word_index(raw_parts)
    return replace_command_word(
        command.script, start, u'{} -lah'.format(raw_parts[start]))


# The error check above is the whole point now; without the output there is
# nothing to tell a listing from a failure.
requires_output = True
