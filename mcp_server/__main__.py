#!/usr/bin/env python3
"""
Main entry point for running the Django MCP server over STDIO transport.
"""
import sys
import os

# Set Django settings BEFORE importing anything else
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mcp_server.minimal_settings')

# Add the current directory to the path so we can import mcp_server
sys.path.insert(0, os.path.dirname(__file__))

from mcp_server import mcp_server

def main():
    """Main entry point for the MCP server."""
    mcp_server.run(transport="stdio")

if __name__ == '__main__':
    main()
