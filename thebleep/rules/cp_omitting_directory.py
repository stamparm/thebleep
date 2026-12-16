from thebleep.specific.sudo import sudo_support
from thebleep.utils import (command_word_index, for_app, raw_script_parts,
                            replace_command_word)


@sudo_support
@for_app('cp')
def match(command):
    output = command.output.lower()
    return 'omitting directory' in output or 'is a directory' in output


@sudo_support
def get_new_command(command):
    raw_parts = raw_script_parts(command.script)
    start = command_word_index(raw_parts)
    return replace_command_word(
        command.script, start, u'{} -a'.format(raw_parts[start]))
