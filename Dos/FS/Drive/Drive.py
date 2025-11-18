from ..SortList import SortList
from ..Directory.Directory import Directory
from ..File.File import File

class Drive:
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
        self.name = str(name)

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
                raise ValueError(f'No \'{name}\' name in this Drive')
            
    def delete(self, name: str):
        try:
            return self.dir.delete(name)
        except ValueError:
            try:
                return self.file.delete(name)
            except ValueError:
                raise ValueError(f'No \'{name}\' name in this Drive')
            
    def rename(self, name: str):
        self.name = str(name)