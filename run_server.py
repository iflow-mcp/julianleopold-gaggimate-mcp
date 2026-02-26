#!/usr/bin/env python3
import sys
import os

# 添加site-packages到路径
sys.path.insert(0, "/app/auto-mcp-upload/.venv/lib/python3.11/site-packages")

from gaggimate_mcp.server import mcp

if __name__ == "__main__":
    mcp.run()