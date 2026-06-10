"""
MCP Server:
This server exposes a tool that reads a markdown file and returns its content.
"""

from mcp.server.fastmcp import FastMCP
#create mcp server called MarkdownServer
mcp=FastMCP("MarkdownServer")
MARKDOWN_FOLDER="markdowns"#storing folder name
import os

@mcp.tool()
def list_markdowns()->list:
     """
    Return all markdown files available.
    """
     return [file for file in os.listdir(MARKDOWN_FOLDER)
            if file.endswith(".md")]
'''
    returns:

[
    "ai.md",
    "python.md",
    "dbms.md"
]
'''

@mcp.tool() #makes the function available to MCP clients
def read_markdown(file_name:str)->str: #input is a string ehich is the filepath and output we get a string
    #if it was single file no need of list_markdowns and instead of file_name file_path
    """
    Read a markdown file.
    Args:
    file_path: Path to markdown file
    Returns:
    Markdown content as string
    """
    file_path=os.path.join(MARKDOWN_FOLDER,file_name)
    #retrieves reqd file from markdowns

    #gives context to llm on why we need to use this tool
    with open(file_path,"r",encoding="utf-8") as file:
        content=file.read()
    return content

@mcp.tool()
def count_words(file_name:str)->int:
    """
    count words in markdown file
    """
    path=os.path.join(MARKDOWN_FOLDER,file_name)
    with open(path,"r",encoding="utf-8") as file:
        text=file.read()
    return len(text.split())

@mcp.tool()
def extract_headings(file_name:str)->list:
    """
    extract headings inside a file
    """
    path=os.path.join(MARKDOWN_FOLDER,file_name)
    with open(path,"r",encoding="utf-8") as file:
        lines=file.readlines() #output is a list within a list and each list contains a line
    headings=[]
    for line in lines:
        if line.startswith("#"):
            headings.append(line.strip()) 
    return headings

#Start MCP Server
if __name__=="__main__":
    mcp.run()
