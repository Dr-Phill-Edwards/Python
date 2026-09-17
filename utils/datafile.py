import pandas
import re

class Datafile:
    def __init__ (file, name):
        file.name = name
        file.data = pandas.read_csv(name)
        file.data.rename(columns = lambda col: re.sub(r'\[.*$', '', col), \
            inplace = True)
        file.data.columns = file.data.columns.str.strip()

    def __str__ (file):
        return(str(file.data))

    def get_column(file, name):
        return file.data[name].to_numpy()

    def get_column_data (file, name):
        return pandas.to_numeric(file.data[name], errors="coerce").to_numpy()


if __name__ == "__main__":
    data = Datafile("data/penguins.csv")
    print(data)


