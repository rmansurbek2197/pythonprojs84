class MissingValuesHandler:
    def __init__(self, data):
        self.data = data

    def detect_missing_values(self):
        missing_values = []
        for i in range(len(self.data)):
            for j in range(len(self.data[i])):
                if self.data[i][j] is None or self.data[i][j] == '':
                    missing_values.append((i, j))
        return missing_values

    def replace_missing_values(self, replacement):
        for i, j in self.detect_missing_values():
            self.data[i][j] = replacement
        return self.data

    def delete_missing_values(self):
        new_data = []
        for i in range(len(self.data)):
            if None not in self.data[i] and '' not in self.data[i]:
                new_data.append(self.data[i])
        return new_data

    def fill_missing_values(self, filler):
        for i, j in self.detect_missing_values():
            self.data[i][j] = filler
        return self.data

    def interpolate_missing_values(self):
        for i in range(len(self.data)):
            for j in range(len(self.data[i])):
                if self.data[i][j] is None or self.data[i][j] == '':
                    if i > 0 and self.data[i-1][j] is not None:
                        self.data[i][j] = self.data[i-1][j]
                    elif i < len(self.data) - 1 and self.data[i+1][j] is not None:
                        self.data[i][j] = self.data[i+1][j]
        return self.data

def main():
    data = [
        [1, 2, None, 4],
        [5, None, 7, 8],
        [9, 10, 11, 12],
        [13, None, 15, 16],
        [17, 18, 19, None]
    ]
    handler = MissingValuesHandler(data)
    print(handler.detect_missing_values())
    print(handler.replace_missing_values(0))
    print(handler.delete_missing_values())
    print(handler.fill_missing_values(0))
    print(handler.interpolate_missing_values())

if __name__ == "__main__":
    main()