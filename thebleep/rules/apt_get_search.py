from thebleep.specific.apt import apt_available
from thebleep.utils import (command_word_index, for_app, raw_script_parts,
                            replace_command_word)

enabled_by_default = apt_available


def _basename(word):
    return word.rsplit('/', 1)[-1].rsplit('\\', 1)[-1]


@for_app('apt-get')
def match(command):
    parts = command.script_parts
    start = command_word_index(parts)
    return (len(parts) > start + 1
            and _basename(parts[start]) == 'apt-get'
            and parts[start + 1] == 'search')


def get_new_command(command):
    raw_parts = raw_script_parts(command.script)
    start = command_word_index(raw_parts)
    executable = raw_parts[start]
    if '/' in executable:
        replacement = executable.rpartition('/')[0] + '/apt-cache'
    elif '\\' in executable:
        replacement = executable.rpartition('\\')[0] + '\\apt-cache'
    else:
        replacement = 'apt-cache'
    return replace_command_word(command.script, start, replacement)


# This rule never looks at what the command printed -- the command itself is
# the whole question -- so it does not need the output. Without saying so it was
# skipped whenever the output was not available, which is every correction where
# re-running the command was declined.
requires_output = False
