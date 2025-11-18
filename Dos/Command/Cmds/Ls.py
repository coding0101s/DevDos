from ...Path import paths

def cmd(args: str):
    dirs = paths['nowItem'].dir
    files = paths['nowItem'].file

    print(' dir: ', end='')
    if dirs.len() != 0:
        for idx in range(dirs.len()):
            if idx == dirs.len()-1:
                print(f'{dirs[idx].name}')
                continue
            print(f'{dirs[idx].name}, ', end='')
    else:
        print()

    print(' file: ', end='')
    if files.len() != 0:
        for idx in range(files.len()):
            if idx == files.len()-1:
                print(f'{files[idx].name}')
                continue
            print(f'{files[idx].name}, ', end='')
    else:
        print()