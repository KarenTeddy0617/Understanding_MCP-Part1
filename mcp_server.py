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

#Start MCP Server
if __name__=="__main__":
    mcp.run()
