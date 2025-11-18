from ...FS.File.File import File
from ...Tools.Path import isAbs, getItem_abs, getItem_rel
from ...Path import paths

def cmd(args: str):
    path = args
    file = None
    try:
        if isAbs(path):
            file = getItem_abs(path)
        else:
            file = getItem_rel(path)
    except ValueError as e:
        print(f' {e}')
        return
        
    if isinstance(file, File):
        print(f' {file}')
    else:
        print(f' {path} This path is not a file')