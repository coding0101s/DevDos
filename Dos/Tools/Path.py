from ..FS.Directory.Directory import Directory
from ..FS.File.File import File
from ..FS.Drive.Drive import Drive
from ..StdFS import Std as fs
from ..Path import paths

def getPath(item: Drive|Directory|File):
    path = ''

    if isinstance(item, Drive):
        path = f'{item.name}/'
    elif isinstance(item, Directory|File):
        results = []
        tempItem = item

        while tempItem.parent != None:
            results.append(f'{tempItem.name}/')
            tempItem = tempItem.parent
        results.append(f'{tempItem.name}/')

        results.reverse()
        for r in results:
            path += r

        path
    else:
        raise ValueError('item instance must be Drive or Directory or File')
    
    return path

def getItem_abs(path: str):
    if path == '/':
        return fs.mainDrive

    items = [i for i in path.split('/') if i != '']

    item = fs.mainDrive

    if items[0] == ':main':
        if len(items) == 1:
            return item

        idx = 0

        while idx < len(items):
            try:
                item = item.read(items[idx])
            except ValueError as e:
                raise ValueError(f'Invaild path => {path}')
            idx += 1
    else:
        raise ValueError(f'Invaild path => {path}')

    return item

def getItem_rel(path: str):
    items = [i for i in path.split('/') if i != '']

    item = paths['nowItem']

    idx = 0

    while idx < len(items):
        if items[idx] == '..':
            if item != fs.mainDrive:
                item = item.parent
            else:
                raise ValueError(f'Top path => {item.name}')
        elif items[idx] == '.':
            idx += 1
            continue
        else:
            try:
                item = item.read(items[idx])
            except ValueError as e:
                raise ValueError(f'Invaild path => {getPath(item) + items[idx]}')
        idx += 1

    return item

def isAbs(path: str):
    if path == '/':
        return True
    
    path = path.split('/')
    if path[0] == ':main':
        return True
    else:
        return False