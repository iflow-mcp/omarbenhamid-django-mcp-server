# Lazy import to avoid Django settings initialization issues
import sys
import os

# Set Django settings before any imports
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mcp_server.minimal_settings')

from .djangomcp import global_mcp_server as mcp_server
from .djangomcp import MCPToolset
from .query_tool import ModelQueryToolset
from .djangomcp import (drf_serialize_output, drf_publish_create_mcp_tool,
                        drf_publish_update_mcp_tool, drf_publish_destroy_mcp_tool,
                        drf_publish_list_mcp_tool)
