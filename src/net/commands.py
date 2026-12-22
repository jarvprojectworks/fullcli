import os


def devLog(t: str = None, prefix: str = "commands"):
    print(f'[{prefix}] {t}')
    return f'from {prefix}: {t}'


class Console:
    def __init__(self):
        devLog('Starting?')
        is_started = input('starting? [Y/n]: ').strip().lower()

        if is_started in ("y", ""):
            while True:
                self.startCmd()
        else:
            devLog('Ending...')
            exit(1)

    def startCmd(self):
        devLog(
            t="Started!\n--- USER INPUT ---",
            prefix="Command Line"
        )

        commands = ['os <cmd> — выполнить системную команду', 'help — список команд', 'exit / quit / 0 — выход']

        # --- USER INPUT ---
        raw_input = input('> ').strip()
        cmd_lower = raw_input.lower()

        print('--- CONSOLE OUTPUT ---')

        if not raw_input:
            return 0

        if cmd_lower.startswith('os '):
            clean_input = raw_input[3:].strip()
            console_output = os.system(clean_input)
            devLog(f'Exit code: {console_output}', "Command Line")

        elif cmd_lower in ("0", "exit", "quit"):
            devLog('program ended', 'last message')
            exit(0)

        elif cmd_lower == "help":
            formatted_cmds = "\n  ".join(commands)
            devLog(f'help -> Commands:\n  {formatted_cmds}')

        else:
            devLog('unknown command', 'error')
            return 1

        return 0

