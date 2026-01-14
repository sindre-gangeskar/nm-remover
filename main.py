from rich.console import Console
from rich.markdown import Markdown
from rich.prompt import Confirm
from rich.theme import Theme
from tkinter import filedialog
from os import path

import os
import sys
import shutil

intro_md = f"""
# node_modules remover  
- Created by **Sindre Gangeskar**  
- repository: https://github.com/sindre-gangeskar/nm-remover
--- 

## Description  
Delete all **node_modules** in a directory and its sub-directories to save space.  
This can be helpful if you'd like to start the projects with a clean slate and perform clean installs of your dependencies.  

"""
md_theme = Theme(
    {
        "markdown.h1": "bold green",
        "markdown.h1.border": "green",
        "markdown.h2": "bold white",
        "markdown.paragraph": "white",
    }
)
console = Console(theme=md_theme)


def scan_dir(root: str, target_name: str, nm_list: list):
    for entry in os.listdir(root):
        full_path = path.join(root, entry)

        if not os.path.isdir(full_path):
            continue

        if entry == target_name:
            nm_list.append(full_path)
        else:
            scan_dir(full_path, target_name, nm_list)


def main():
    console.print(
        Markdown(
            intro_md,
            code_theme="dracula",
        )
    )
    folder_path = filedialog.askdirectory(
        title="Select folder for node_modules scanning"
    )

    if not folder_path:
        sys.exit()

    nm_list = []
    scan_dir(folder_path, "node_modules", nm_list)

    if len(nm_list) == 0:
        console.print("[magenta]No node_modules directories found. [/magenta]")
        console.input("Press any key to exit...")
        sys.exit()
    else:
        data_md = f"""
# node_modules found: 0  

Root path: {folder_path}

| Directory |
|---|
"""
        for nm in nm_list:
            data_md += f"| {nm} |\n"
        
        data_md = data_md.replace("node_modules found: 0", f"**node_modules found: {len(nm_list)}**")
        console.print(Markdown(data_md, code_theme="monokai"))

        if Confirm.ask(
            f"\nThis process will [red bold]delete[/red bold] all node_modules listed.\nProceed?",
            default=False,
        ):
            for entry in nm_list:
                shutil.rmtree(entry)
                console.print(f"[red bold]Deleting: {entry}[/red bold]")
        else:
            console.print("Operation canceled.")
            sys.exit()


if __name__ == "__main__":
    main()
