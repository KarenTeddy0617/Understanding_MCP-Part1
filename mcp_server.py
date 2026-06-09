"""
MCP Server:
This server exposes a tool that reads a markdown file and returns its content.
"""

from mcp.server.fastmcp import FastMCP
#create mcp server called MarkdownServer
mcp=FastMCP("MarkdownServer")

@mcp.tool() #makes the function available to MCP clients
def read_markdown(file_path:str)->str: #input is a string ehich is the filepath and output we get a string
    """
    Read a markdown file.
    Args:
    file_path: Path to markdown file
    Returns:
    Markdown content as string
    """
    #gives context to llm on why we need to use this tool
    with open(file_path,"r",encoding="utf-8") as file:
        content=file.read()
    return content

#Start MCP Server
if __name__=="__main__":
    mcp.run()
