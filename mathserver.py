from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a:int,b:int)->int:
    """Add two numbers together"""
    return a + b

@mcp.tool()
def subtract(a:int,b:int)->int:
    """Subtract two numbers"""
    return a - b

@mcp.tool()
def multiply(a:int,b:int)->int:
    """Multiply two numbers"""
    return a * b

@mcp.tool()
def divide(a:int,b:int)->int:
    """Divide two numbers"""
    return a / b

@mcp.tool()
def power(a:int,b:int)->int:
    """Raise a number to a power"""
    return a ** b

@mcp.tool()
def sqrt(a:int)->int:
    """Take the square root of a number"""
    return a ** 0.5

@mcp.tool()
def cube(a:int)->int:
    """Cube a number"""
    return a ** 3

@mcp.tool()
def square(a:int)->int:
    """Square a number"""
    return a ** 2

#The transport = "stdio" means that the server will communicate with the client over the standard input and output streams.

#Use standard input/output to receive and respond to tool function calls

if __name__ == "__main__":
    mcp.run(transport="stdio")
