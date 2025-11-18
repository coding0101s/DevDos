from .Cmds import Ls as ls
from .Cmds import Cd as cd
from .Cmds import Mkdir as mkdir
from .Cmds import Echo as echo
from .Cmds import Open as open
from .Cmds import Rm as rm
from .Cmds import Move as move
from .Cmds import Copy as copy
from .Cmds import Em as em
from .Cmds import Clear as clear

cmds = {
    'ls':ls.cmd,
    'cd':cd.cmd,
    'mkdir':mkdir.cmd,
    'echo':echo.cmd,
    'open':open.cmd,
    'rm':rm.cmd,
    'move':move.cmd,
    'copy':copy.cmd,
    'em':em.cmd,
    'clear':clear.cmd
}