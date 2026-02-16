import markdown as m


class Converter:
    def __init__(self, file=None):
        self.file = file
        self.lines = []
        self.html = ""
        self.html_Start = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Document</title>
    <link rel="stylesheet" href="/home/graecen8/code/obby/src/base.css">
</head>
<body>
"""
        self.html_End = """</body>
</html>
"""

    def get_text(self):
        lines = []
        # Use self.file if provided, otherwise default to test.md
        file_to_read = self.file if self.file else "test.md"
        with open(file_to_read) as f:
            file = f.read()
        for line in file.split("\n"):
            lines.append(line)
        self.lines = lines

    def convert(self):
        # Reset html to avoid duplication on multiple calls
        self.html = ""
        for line in self.lines:
            htmlLine = m.markdown(line)
            self.html += htmlLine
        return self.html

    def build(self):
        self.html = self.html_Start + self.html + self.html_End
        return self.html

    def save(self, file):
        with open(file, "w") as f:
            f.write(self.html)

    def get_html(self):
        return self.html

    def full(self, file=None, save=True, save_file="test.html"):
        if file:
            self.file = file
        self.get_text()
        self.convert()
        self.build()
        if save:
            self.save(save_file)
        else:
            return self.html


def main():
    converter = Converter()
    converter.full("test.md", save=True, save_file="example.html")


if __name__ == "__main__":
    main()
    print("done")

