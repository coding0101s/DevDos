from ...Tools.Naming import isInvaild

class File:
    def __init__(self):
        self.typeTable = {
            'txt':'text',
            'bat':'bat'
        }

        self.name = ''
        self.content = ''
        self.type = ''

        self.parent = None

    def __str__(self):
        return self.content

    def init(self, name: str, content: str):
        if isInvaild(name):
            raise ValueError(f'Invalid name => {name}')

        self.name = str(name).strip()
        self.content = str(content)
        try:
            self.type = self.typeTable[self.name.split('.')[-1]]
        except:
            self.type = 'unknow'
    
    def setContent(self, content: str):
        self.content = str(content)

    def rename(self, name: str):
        self.name = str(name)

    def write(self, content: str):
        self.content += str(content)

    def read(self):
        return self.content