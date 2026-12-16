from thebleep.utils import (command_word_index, for_app, raw_script_parts,
                            replace_command_word)


@for_app('ag')
def match(command):
    # `in`, not `endswith(... '\n')`: the pane and instant-mode readers strip
    # the output, so the trailing newline is only ever there after a replay.
    return 'run ag with -Q' in command.output


def get_new_command(command):
    parts = raw_script_parts(command.script)
    start = command_word_index(parts)
    return replace_command_word(
        command.script, start, u'{} -Q'.format(parts[start]))
