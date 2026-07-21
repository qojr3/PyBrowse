import os
import tempfile


class NewTab:

    def __init__(self):
        self.file = "pybrowse_newtab.html"



    def create(
        self,
        bookmarks=None,
        history=None
    ):

        bookmark_html = ""

        if bookmarks:

            for item in bookmarks:

                bookmark_html += f"""
                <a class="link" href="{item['url']}">
                    ⭐ {item['title']}
                </a>
                """



        history_html = ""

        if history:

            for item in history[-5:]:

                history_html += f"""
                <a class="link" href="{item['url']}">
                    🕘 {item['title']}
                </a>
                """



        html = f"""
<!DOCTYPE html>

<html>

<head>

<title>PyBrowse</title>


<style>

body {{
    background: #202124;
    color: white;
    font-family: Arial;
    text-align: center;
    padding-top: 100px;
}}


.logo {{
    font-size: 70px;
    font-weight: bold;
}}


input {{

    width: 500px;
    height: 45px;
    border-radius: 25px;
    border: none;
    padding-left: 20px;
    font-size: 18px;

}}


.link {{

    display: block;
    margin: 10px;
    color: #8ab4f8;
    text-decoration: none;

}}


</style>


</head>


<body>


<div class="logo">
PyBrowse
</div>


<br>


<form action="https://www.google.com/search">

<input 
name="q"
placeholder="Search PyBrowse..."
>


</form>


<h2>
⭐ Bookmarks
</h2>

{bookmark_html}


<h2>
🕘 Recent
</h2>

{history_html}


</body>

</html>
"""


        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(html)



        return os.path.abspath(self.file)