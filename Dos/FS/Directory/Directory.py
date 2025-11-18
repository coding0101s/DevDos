from ..SortList import SortList
from ..File.File import File
from ...Tools.Naming import isInvaild

class Directory:
    pass

class Dir(Directory):
    def __init__(self):
        self.name = ''

        self.parent = None

        self.dir = SortList()
        self.file = SortList()

    def __str__(self):
        ls = ''

        for d in self.dir:
            ls += d.name + ' '

        for f in self.file:
            ls += f.name + ' '

        return str(ls)    

    def init(self, name: str):
        if isInvaild(name):
            raise ValueError(f'Invalid name => {name}')
        
        self.name = str(name).strip()

    def write(self, subitem: Directory|File):
        if isinstance(subitem, Directory):
            subitem.parent = self
            self.dir.append(subitem)
        elif isinstance(subitem, File):
            subitem.parent = self
            self.file.append(subitem)
        else:
            raise ValueError('subitem instance must be Directory or File')
        
    def read(self, name: str):
        try:
            return self.dir.find(name)
        except ValueError:
            try:
                return self.file.find(name)
            except ValueError:
                raise ValueError(f'No \'{name}\' name in this Directory')
            
    def delete(self, name: str):
        try:
            return self.dir.delete(name)
        except ValueError:
            try:
                return self.file.delete(name)
            except ValueError:
                raise ValueError(f'No \'{name}\' name in this Directory')
            
    def rename(self, name: str):
        self.name = str(name)