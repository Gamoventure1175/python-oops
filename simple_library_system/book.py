class Book:
    def __init__(self, title: str, author: str, is_issued=False):
        self.title = title
        self.author = author
        self.is_issued = is_issued

    def __repr__(self) -> str:
        return f"""    
title: {self.title}
author: {self.author}
    """
