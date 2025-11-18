from ...Tools.Path import getPath, getItem_abs, getItem_rel, isAbs
from ...StdFS import Std as fs
from ...FS.File.File import File
from ...Path import paths

def cmd(args: str):
    tempItem = fs.mainDrive

    if isAbs(args):
        try:
            tempItem = getItem_abs(args)
        except ValueError as e:
            print(f' {e}')
            return
    else:
        try:
            tempItem = getItem_rel(args)
        except ValueError as e:
            print(f' {e}')
            return
        
                
    if isinstance(tempItem, File):
        print(f' Invaild path => {getPath(tempItem)}')
        return
    
    paths['nowItem'] = tempItem