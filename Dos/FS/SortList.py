class SortList:
    def __init__(self):
        self.value = []

    def __getitem__(self, index):
        if index < self.len():
            return self.value[index]
        else:
            raise IndexError('Sequence index out of range.')
        
    def len(self):
        return len(self.value)
    
    def names(self):
        names = [v.name for v in self.value]
        return names

    def append(self, value):
        if value.name in self.names():
            raise ValueError('A value with the same name is already in the list')

        valueLen = self.len()

        if valueLen > 1:
            for idx in range(valueLen):
                if value.name < self.value[idx].name:
                    self.value.insert(idx, value)
                    return
        elif valueLen == 1:
            if value.name < self.value[0].name[0]:
                self.value.insert(0, value)
                return
            
        self.value.append(value)

    def delete(self, value=None):
        if value == None:
            return self.value.pop()
        
        for idx in range(self.len()):
            if self.value[idx].name == value:
                return self.value.pop(idx)
        
        raise ValueError(f'No \'{value}\' name in this list')
    
    def find(self, value):
        for v in self.value:
            if v.name == value:
                return v

        raise ValueError(f'No \'{value}\' name in this list')