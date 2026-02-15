#!/usr/bin/env python3
"""
Agent Orchestration Patterns – Entry Point

Run this file to execute a sample orchestration flow.
"""

from examples.simple_chain import run as run_simple_chain


def main():
    print("=== Agent Orchestration Patterns ===\n")
    print("Running: Simple Chain Example")
    run_simple_chain()


if __name__ == "__main__":
    main()
