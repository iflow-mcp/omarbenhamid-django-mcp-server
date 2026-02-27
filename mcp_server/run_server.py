#!/usr/bin/env python3
"""
Wrapper script to run the Django MCP server with proper environment setup.
"""
import sys
import os

# Set Django settings BEFORE any imports
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mcp_server.minimal_settings')

# Import and run
from mcp_server import mcp_server

def main():
    """Main entry point for the MCP server."""
    mcp_server.run(transport="stdio")

if __name__ == '__main__':
    main()
