"""Checks for the up-inline mod of Atuin.

  python3 inline.py zsh     with up_arrow_inline = true, Up/Down in a real zsh step through Atuin history inline
  python3 inline.py bash    the same in bash 4 or newer (skipped, with a note, if there is none)
  python3 inline.py docs    the configuration reference and the sample config.toml describe up_arrow_inline
  python3 inline.py stock   what must not change: without the setting, atuin init binds Up to the search UI

Each run uses a temporary HOME with its own Atuin database, seeded with a few commands. No network.
atuin is $ATUIN_BIN or $MODJOLT_BUILD/atuin.
"""
import os
import pty
import re
import select
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ATUIN = Path(os.environ.get('ATUIN_BIN') or Path(os.environ.get('MODJOLT_BUILD', '.')) / 'atuin').resolve()
UP, DOWN, ENTER = '\x1b[A', '\x1b[B', '\r'
SEED = ['echo m-first', 'echo m-alpha-one', 'printf "m-%s\\n" middle', 'echo m-alpha-two', 'echo m-last']
ANSI = re.compile(r'\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*\x07|\x1b[=>()][0-9A-Za-z]?|\r')


def fail(msg):
    print('FAIL: ' + msg)
    sys.exit(1)


def ok(msg):
    print('ok: ' + msg)


class World:
    def __init__(self, inline):
        self.root = Path(os.path.realpath(tempfile.mkdtemp(prefix='atuin-')))
        bindir = self.root / 'bin'
        bindir.mkdir()
        shutil.copy2(ATUIN, bindir / 'atuin')
        home = self.root / 'home'
        (home / '.config' / 'atuin').mkdir(parents=True)
        (home / '.config' / 'atuin' / 'config.toml').write_text(
            'update_check = false\nauto_sync = false\nsync_address = "http://127.0.0.1:9"\n'
            + ('up_arrow_inline = true\n' if inline else ''))
        self.env = {'HOME': str(home), 'PATH': f'{bindir}{os.pathsep}/usr/bin:/bin', 'TERM': 'xterm-256color',
                    'LANG': 'en_US.UTF-8', 'XDG_CONFIG_HOME': str(home / '.config'),
                    'XDG_DATA_HOME': str(home / '.local' / 'share'), 'ATUIN_LOG': 'error'}
        self.env['ATUIN_SESSION'] = self.atuin('uuid').strip()
        for cmd in SEED:
            hid = self.atuin('history', 'start', '--', cmd).strip()
            self.atuin('history', 'end', '--exit', '0', '--duration', '1000', '--', hid)
            time.sleep(0.02)
        self.env.pop('ATUIN_SESSION')

    def atuin(self, *args):
        r = subprocess.run([str(self.root / 'bin' / 'atuin'), *args], env=self.env, capture_output=True, text=True)
        if r.returncode != 0:
            fail(f'atuin {" ".join(args)} exited {r.returncode}: {r.stderr[-400:]}')
        return r.stdout

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


class Shell:
    """A shell in a pseudo-terminal. type() sends keys; run() presses Enter and returns what the command printed."""

    def __init__(self, argv, env, prompt):
        self.prompt = prompt
        self.pid, self.fd = pty.fork()
        if self.pid == 0:
            os.execvpe(argv[0], argv, env)
        self.buf = ''
        self.read_until_prompt(timeout=20)

    def read(self, timeout):
        end = time.time() + timeout
        out = ''
        while time.time() < end:
            r, _, _ = select.select([self.fd], [], [], 0.05)
            if r:
                try:
                    data = os.read(self.fd, 65536).decode(errors='replace')
                except OSError:
                    break
                out += data
                if data.endswith('\x1b[6n'):
                    os.write(self.fd, b'\x1b[1;1R')
        return out

    def read_until_prompt(self, timeout=10):
        end, out = time.time() + timeout, ''
        while time.time() < end:
            out += self.read(0.2)
            if ANSI.sub('', out).rstrip().endswith(self.prompt.strip()):
                return out
        fail(f'no prompt within {timeout}s; got {ANSI.sub("", out)[-400:]!r}')

    def type(self, *keys):
        for k in keys:
            os.write(self.fd, k.encode())
            self.raw = self.read(0.6)
            if '\x1b[?1049h' in self.raw:
                fail('the full-screen search UI opened (alternate screen)')

    def run(self):
        os.write(self.fd, ENTER.encode())
        out = self.read_until_prompt()
        lines = [l.strip() for l in ANSI.sub('', out).split('\n')]
        return [l for l in lines if l.startswith('m-')]

    def close(self):
        try:
            os.write(self.fd, b'exit\r')
            time.sleep(0.3)
            os.kill(self.pid, 9)
        except OSError:
            pass


CASES = [
    ('Up on an empty line, Enter', [UP], 'm-last'),
    ('"echo m-alpha", Up, Up, Down, Enter', ['echo m-alpha', UP, UP, DOWN], 'm-alpha-two'),
    ('"echo m-alpha", Up, Up, Enter', ['echo m-alpha', UP, UP], 'm-alpha-one'),
    ('"echo m-al", Up, Down (back to what was typed), Enter', ['echo m-al', UP, DOWN], 'm-al'),
    ('"echo m-first", Up past the only match, Enter', ['echo m-first', UP, UP, UP], 'm-first'),
    ('"printf", Up, Enter (prefix match with quotes)', ['printf', UP], 'm-middle'),
]


def drive(w, argv, rc_name, rc_text, shell):
    rc = w.root / rc_name
    rc.write_text(rc_text)
    env = dict(w.env, ZDOTDIR=str(w.root))
    sh = Shell(argv(rc), env, 'P> ')
    try:
        for what, keys, want in CASES:
            sh.type(*keys)
            got = sh.run()
            if got != [want]:
                fail(f'{shell}: {what} should run the command printing {want!r}, it printed {got!r}')
            ok(f'{shell}: {what} -> {want}')
    finally:
        sh.close()


def zsh():
    w = World(inline=True)
    try:
        drive(w, lambda rc: ['zsh', '-d', '-i'], '.zshrc', "PS1='P> '\neval \"$(atuin init zsh)\"\n", 'zsh')
        print('OK: in zsh, Up and Down step through Atuin history on the command line, without the search UI')
    finally:
        w.close()


def find_bash():
    for cand in [os.environ.get('BASH_FOR_CHECK'), shutil.which('bash'), '/opt/homebrew/bin/bash', '/usr/local/bin/bash', '/bin/bash']:
        if cand and os.path.exists(cand):
            v = subprocess.run([cand, '-c', 'echo ${BASH_VERSINFO[0]}'], capture_output=True, text=True).stdout.strip()
            if v.isdigit() and int(v) >= 4:
                return cand
    return None


def bash():
    b = find_bash()
    if not b:
        print('note: no bash 4 or newer here (macOS ships bash 3.2), so the bash check is skipped')
        print('OK: nothing to check')
        return
    w = World(inline=True)
    try:
        w.env['PATH'] = f'{Path(b).parent}{os.pathsep}' + w.env['PATH']
        drive(w, lambda rc: [b, '--noprofile', '--rcfile', str(rc), '-i'], 'bashrc',
              "PS1='P> '\neval \"$(atuin init bash)\"\n", 'bash')
        print('OK: in bash, Up and Down step through Atuin history on the command line, without the search UI')
    finally:
        w.close()


def stock():
    w = World(inline=False)
    try:
        z = w.atuin('init', 'zsh')
        if "bindkey -M emacs '^[[A' atuin-up-search" not in z or "atuin-up-inline\n" in z.replace("zle -N atuin-up-inline _atuin_up_inline\n", ''):
            fail('without up_arrow_inline, atuin init zsh should bind Up to atuin-up-search as before')
        b = w.atuin('init', 'bash')
        if "atuin-bind -m emacs      '\\e[A' atuin-up-search-emacs" not in b or '__atuin_bind_up_inline=true' in b:
            fail('without up_arrow_inline, atuin init bash should bind Up to the search UI as before')
        f = w.atuin('init', 'fish')
        if 'bind up _atuin_bind_up' not in f:
            fail('atuin init fish should be unchanged')
        ok('without up_arrow_inline: atuin init zsh, bash and fish bind Up to the search UI as before')
        print('OK: the default up arrow is unchanged')
    finally:
        w.close()


def docs():
    src = Path(os.getcwd())
    ref = (src / 'docs' / 'docs' / 'configuration' / 'config.md').read_text()
    if '### `up_arrow_inline`' not in ref or 'Default: `false`' not in ref.split('### `up_arrow_inline`')[-1][:200]:
        fail('docs/docs/configuration/config.md should have an `up_arrow_inline` section with its default')
    ok('the configuration reference has an up_arrow_inline section, default false')
    sample = (src / 'crates' / 'atuin-client' / 'config.toml').read_text()
    if '# up_arrow_inline = false' not in sample:
        fail('the sample config.toml should list `# up_arrow_inline = false`')
    ok('the sample config.toml lists up_arrow_inline')
    print('OK: up_arrow_inline is documented')


if __name__ == '__main__':
    {'zsh': zsh, 'bash': bash, 'docs': docs, 'stock': stock}[sys.argv[1]]()
