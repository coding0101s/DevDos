helps = {
    'cd [path]':'Change path',
    'clear':'Clear the screen',
    'copy [file] > [path]':'Copy a file',
    'echo [content] > [file]':'Create a file or copy a value',
    'em [directory]':'Empty Directory',
    'help':'Output this help',
    'ls':'Output sub-items in the current path',
    'mkdir [directory]':'Create Directory',
    'move [item] > [path]':'Moving Items',
    'open [file]':'File Content Output',
    'rm [item]':'Remove an item',
}

def cmd(args: str):
    print('-- help --')
    for key, value in enumerate(helps):
        print(f' {key} - {value}')
